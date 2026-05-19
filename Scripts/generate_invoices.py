from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display
import os

SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR  = r"D:\Projects\uipath-invoice-bot\Input"
os.makedirs(OUTPUT_DIR, exist_ok=True)

pdfmetrics.registerFont(TTFont("Amiri",      os.path.join(SCRIPT_DIR, "Amiri-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Amiri-Bold", os.path.join(SCRIPT_DIR, "Amiri-Bold.ttf")))

def ar(text):
    return get_display(arabic_reshaper.reshape(text))

# ── Column x-positions (left edge of each column) ──────────────────────────
W, H      = A4
MARGIN    = 10 * mm
COL_DESC  = MARGIN + 5*mm          # Description
COL_QTY   = 105 * mm               # Qty
COL_UNIT  = 125 * mm               # Unit Price
COL_AMT   = 158 * mm               # Amount
COL_RIGHT = W - MARGIN             # right-flush anchor

ROW_H     = 9  * mm
HEADER_H  = 8  * mm

invoices = [
    {
        "number": "INV-2025-001",
        "vendor": "Al Noor Medical Supplies Co.",
        "vendor_ar": "شركة النور للمستلزمات الطبية",
        "vat": "310122445600003",
        "date": "2025-01-15", "due": "2025-02-15", "po": "PO-BUPA-4421",
        "items": [
            ("Medical Gloves, Latex-Free (Box x50)",         4,  320.00),
            ("Surgical Masks N95 (Pack x100)",               6,  180.00),
            ("Disposable Syringes 5ml (Box x200)",           3,  260.00),
            ("Antiseptic Solution 500ml (Carton x12)",       5,  145.00),
            ("First Aid Kit - Standard (Unit)",              8,   95.00),
            ("Sterile Gauze Pads (Pack x100)",              10,   48.00),
        ],
    },
    {
        "number": "INV-2025-002",
        "vendor": "Gulf Tech Solutions Ltd.",
        "vendor_ar": "شركة حلول الخليج التقنية",
        "vat": "300187623400003",
        "date": "2025-02-03", "due": "2025-03-03", "po": "PO-BUPA-4438",
        "items": [
            ("Enterprise Firewall License (Annual)",         2, 4500.00),
            ("Cisco Network Switch 48-Port",                 3, 1850.00),
            ("Structured Cabling Installation (per floor)",  4,  980.00),
            ("IT Support & Maintenance (Monthly)",           2, 1200.00),
            ("UPS Battery Backup System",                    5,  650.00),
            ("Rack Mount Server Cabinet 42U",                1, 2400.00),
        ],
    },
    {
        "number": "INV-2025-003",
        "vendor": "Riyadh Office Supplies Co.",
        "vendor_ar": "شركة الرياض للمستلزمات المكتبية",
        "vat": "300412788100003",
        "date": "2025-02-20", "due": "2025-03-20", "po": "PO-BUPA-4455",
        "items": [
            ("A4 Copy Paper 80gsm (Box x5 Reams)",          20,   85.00),
            ("Ballpoint Pens Blue (Box x50)",               10,   32.00),
            ("Stapler Heavy Duty + 5000 Staples",           12,   55.00),
            ("Whiteboard Markers Set (12 Colors)",          15,   28.00),
            ("Printer Toner HP LaserJet (Black)",            6,  210.00),
            ("File Folders A4 Suspension (Box x50)",         8,   64.00),
        ],
    },
    {
        "number": "INV-2025-004",
        "vendor": "Saudi Logistics & Transport Ltd.",
        "vendor_ar": "الشركة السعودية للخدمات اللوجستية",
        "vat": "300598741200003",
        "date": "2025-03-08", "due": "2025-04-08", "po": "PO-BUPA-4467",
        "items": [
            ("Freight - Riyadh to Jeddah (Full Truck)",      3, 1800.00),
            ("Freight - Riyadh to Dammam (Half Truck)",      2,  950.00),
            ("Cold Chain Transport - Medical Cargo",          1, 3200.00),
            ("Warehousing Service (Monthly, 200sqm)",         1, 2400.00),
            ("Last-Mile Delivery - Urban Zone (per drop)",   40,   85.00),
            ("Packaging & Palletization (per pallet)",       15,  120.00),
        ],
    },
    {
        "number": "INV-2025-005",
        "vendor": "Al Madar Trading Est.",
        "vendor_ar": "مؤسسة المدار للتجارة",
        "vat": "311045632900003",
        "date": "2025-03-22", "due": "2025-04-22", "po": "PO-BUPA-4489",
        "items": [
            ("Executive Office Chair - Ergonomic",           6,  780.00),
            ("Height-Adjustable Standing Desk",              4,  950.00),
            ("3-Drawer Mobile Pedestal Cabinet",             8,  320.00),
            ("4-Person Meeting Table (180x90cm)",            2, 1650.00),
            ("Whiteboard 120x180cm with Stand",              3,  430.00),
            ("Acoustic Office Partition Panel (per unit)",  10,  275.00),
        ],
    },
]


def draw_header(c, inv):
    # Dark blue header band
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(0, H - 58*mm, W, 58*mm, fill=1, stroke=0)

    # Vendor name (EN)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(15*mm, H - 17*mm, inv["vendor"])

    # Vendor name (AR)
    c.setFont("Amiri-Bold", 13)
    c.drawString(15*mm, H - 27*mm, ar(inv["vendor_ar"]))

    c.setFont("Helvetica", 8)
    c.drawString(15*mm, H - 36*mm, f"VAT Registration No: {inv['vat']}")
    c.drawString(15*mm, H - 43*mm, "Tel: +966 11 000 0000  |  info@company.com.sa")
    c.setFont("Amiri", 8)
    c.drawString(15*mm, H - 50*mm, ar("المملكة العربية السعودية | Kingdom of Saudi Arabia"))

    # INVOICE title
    c.setFillColor(colors.HexColor("#f0a500"))
    c.setFont("Helvetica-Bold", 30)
    c.drawRightString(COL_RIGHT, H - 22*mm, "INVOICE")

    c.setFont("Amiri-Bold", 13)
    c.drawRightString(COL_RIGHT, H - 31*mm, ar("فاتورة ضريبية"))

    c.setFillColor(colors.white)
    c.setFont("Helvetica", 8.5)
    c.drawRightString(COL_RIGHT, H - 39*mm, f"Invoice No: {inv['number']}")
    c.drawRightString(COL_RIGHT, H - 46*mm, f"Date: {inv['date']}   |   Due: {inv['due']}")
    c.drawRightString(COL_RIGHT, H - 53*mm, f"PO Ref: {inv['po']}")


def draw_bill_to(c, inv):
    top = H - 60*mm
    box_h = 20*mm
    c.setFillColor(colors.HexColor("#eef3f8"))
    c.rect(MARGIN, top - box_h, W - 2*MARGIN, box_h, fill=1, stroke=0)

    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.setFont("Helvetica-Bold", 9)
    c.drawString(15*mm, top - 6*mm, "BILL TO:")

    c.setFont("Amiri-Bold", 9)
    c.drawRightString(COL_RIGHT, top - 6*mm, ar("الفاتورة إلى:"))

    c.setFillColor(colors.HexColor("#222222"))
    c.setFont("Helvetica", 9)
    c.drawString(15*mm, top - 12*mm, "Bupa Arabia for Cooperative Insurance Co.")
    c.drawString(15*mm, top - 18*mm,
                 "VAT No: 300000458310003  |  P.O. Box 31445, Riyadh 11497, Saudi Arabia")

    return top - box_h  # returns y position below this section


def draw_table_header(c, y):
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(MARGIN, y - HEADER_H, W - 2*MARGIN, HEADER_H, fill=1, stroke=0)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(COL_DESC,  y - 5.5*mm, "Description")
    c.drawString(COL_QTY,   y - 5.5*mm, "Qty")
    c.drawString(COL_UNIT,  y - 5.5*mm, "Unit Price (SAR)")
    c.drawString(COL_AMT,   y - 5.5*mm, "Amount (SAR)")

    c.setFont("Amiri-Bold", 9)
    c.drawRightString(COL_RIGHT, y - 5.5*mm, ar("المجموع"))

    return y - HEADER_H


def draw_items(c, items, y):
    subtotal = 0
    for i, (desc, qty, unit) in enumerate(items):
        # Alternate row shading
        if i % 2 == 0:
            c.setFillColor(colors.HexColor("#f7fafd"))
            c.rect(MARGIN, y - ROW_H, W - 2*MARGIN, ROW_H, fill=1, stroke=0)

        line_total = round(qty * unit, 2)
        subtotal  += line_total

        c.setFillColor(colors.HexColor("#222222"))
        c.setFont("Helvetica", 8.5)
        c.drawString(COL_DESC, y - ROW_H + 3*mm, desc)
        c.drawString(COL_QTY,  y - ROW_H + 3*mm, str(qty))
        c.drawString(COL_UNIT, y - ROW_H + 3*mm, f"{unit:,.2f}")
        c.drawString(COL_AMT,  y - ROW_H + 3*mm, f"{line_total:,.2f}")

        # Row separator
        c.setStrokeColor(colors.HexColor("#dce8f0"))
        c.setLineWidth(0.3)
        c.line(MARGIN, y - ROW_H, W - MARGIN, y - ROW_H)

        y -= ROW_H

    return y, round(subtotal, 2)


def draw_totals_and_footer(c, inv, y, subtotal):
    vat   = round(subtotal * 0.15, 2)
    total = round(subtotal + vat,  2)

    # Gap between items and totals box
    y -= 6*mm

    box_x = 115*mm
    box_w = W - box_x - MARGIN

    # Subtotal / VAT box
    c.setFillColor(colors.HexColor("#f0f5fa"))
    c.setStrokeColor(colors.HexColor("#1a3c5e"))
    c.setLineWidth(0.4)
    c.rect(box_x, y - 20*mm, box_w, 20*mm, fill=1, stroke=1)

    c.setFillColor(colors.HexColor("#333333"))
    c.setFont("Helvetica", 9)
    c.drawString(box_x + 3*mm, y -  7*mm, "Subtotal:")
    c.drawRightString(box_x + box_w - 3*mm, y -  7*mm, f"SAR {subtotal:,.2f}")
    c.drawString(box_x + 3*mm, y - 15*mm, "VAT (15%):")
    c.drawRightString(box_x + box_w - 3*mm, y - 15*mm, f"SAR {vat:,.2f}")

    # Total due band
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(box_x, y - 31*mm, box_w, 10*mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(box_x + 3*mm,           y - 25*mm, "TOTAL DUE:")
    c.drawRightString(box_x + box_w - 3*mm, y - 25*mm, f"SAR {total:,.2f}")

    # Payment notes (left of totals box)
    c.setFillColor(colors.HexColor("#444444"))
    c.setFont("Helvetica-Bold", 8)
    c.drawString(15*mm, y - 7*mm, "Payment Terms:")
    c.setFont("Helvetica", 8)
    c.drawString(15*mm, y - 13*mm, "Payment due within 30 days of invoice date.")
    c.drawString(15*mm, y - 19*mm, "Bank: Al Rajhi Bank")
    c.drawString(15*mm, y - 25*mm, "IBAN: SA03 8000 0000 6080 1016 7519")
    c.drawString(15*mm, y - 31*mm, f"Account: {inv['vendor']}")

    # Footer band
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(0, 0, W, 14*mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica", 7.5)
    c.drawCentredString(W/2, 9*mm,
        "This is a computer-generated tax invoice per ZATCA e-invoicing regulations (FATOORAH).")
    c.setFont("Amiri", 8)
    c.drawCentredString(W/2, 4*mm,
        ar("فاتورة ضريبية إلكترونية وفقاً لأنظمة هيئة الزكاة والضريبة والجمارك"))


def draw_invoice(inv):
    filename = os.path.join(OUTPUT_DIR, f"{inv['number']}.pdf")
    c = canvas.Canvas(filename, pagesize=A4)

    draw_header(c, inv)
    y = draw_bill_to(c, inv)
    y -= 4*mm                        # small gap before table
    y  = draw_table_header(c, y)
    y, subtotal = draw_items(c, inv["items"], y)
    draw_totals_and_footer(c, inv, y, subtotal)

    c.save()
    print(f"Created: {filename}")


for inv in invoices:
    draw_invoice(inv)

print(f"\nAll {len(invoices)} invoices generated in: {OUTPUT_DIR}")