from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display
import os
import random
from datetime import datetime, timedelta

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = r"D:\Projects\uipath-invoice-bot\Input"
os.makedirs(OUTPUT_DIR, exist_ok=True)

pdfmetrics.registerFont(TTFont("Amiri",      os.path.join(SCRIPT_DIR, "Amiri-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Amiri-Bold", os.path.join(SCRIPT_DIR, "Amiri-Bold.ttf")))

def ar(text):
    return get_display(arabic_reshaper.reshape(text))

VENDORS = [
    ("Al Noor Medical Supplies Co.",       "شركة النور للمستلزمات الطبية",        "310122445600003"),
    ("Gulf Tech Solutions Ltd.",           "شركة حلول الخليج التقنية",             "300187623400003"),
    ("Riyadh Office Supplies Co.",         "شركة الرياض للمستلزمات المكتبية",     "300412788100003"),
    ("Saudi Logistics & Transport Ltd.",   "الشركة السعودية للخدمات اللوجستية",   "300598741200003"),
    ("Al Madar Trading Est.",              "مؤسسة المدار للتجارة",                 "311045632900003"),
    ("Arabian Health Equipment Co.",       "شركة الجزيرة للمعدات الصحية",         "300712345600003"),
    ("Najd Cleaning Services Co.",         "شركة نجد للخدمات التنظيفية",           "310234567800003"),
    ("Al Faris Catering Group",            "مجموعة الفارس للتموين",               "300345678900003"),
    ("Saudi Security Systems Ltd.",        "شركة الأمن السعودي للأنظمة",          "311456789100003"),
    ("Hail Medical Devices Co.",           "شركة حائل للأجهزة الطبية",            "300567891200003"),
    ("Eastern Province IT Solutions",      "حلول تقنية المعلومات للمنطقة الشرقية","310678912300003"),
    ("Al Rawabi Furniture Factory",        "مصنع الروابي للأثاث",                 "300789123400003"),
    ("Makkah Construction & Maintenance",  "شركة مكة للإنشاء والصيانة",           "311890234500003"),
    ("Taif Pharmaceutical Supplies",       "مستلزمات الطائف الصيدلانية",          "300901345600003"),
    ("Jubail Industrial Supplies Co.",     "شركة الجبيل للمستلزمات الصناعية",     "311012456700003"),
]

ITEM_POOLS = {
    "medical": [
        ("Medical Gloves Latex-Free (Box x50)", 80, 400),
        ("Surgical Masks N95 (Pack x100)", 50, 250),
        ("Disposable Syringes 5ml (Box x200)", 100, 350),
        ("Antiseptic Solution 500ml (Carton x12)", 60, 200),
        ("First Aid Kit Standard (Unit)", 200, 600),
        ("Sterile Gauze Pads (Pack x100)", 20, 80),
        ("Blood Pressure Monitor Digital", 300, 900),
        ("Pulse Oximeter Fingertip", 80, 250),
        ("Infrared Thermometer (Unit)", 120, 400),
        ("Wheelchair Standard (Unit)", 800, 2500),
    ],
    "it": [
        ("Laptop Dell Latitude 5540", 3500, 6000),
        ("Wireless Mouse & Keyboard Set", 80, 200),
        ("27-inch Monitor Full HD", 700, 1500),
        ("Network Switch 24-Port", 900, 2000),
        ("Structured Cabling (per point)", 150, 400),
        ("UPS 1500VA Battery Backup", 500, 900),
        ("Firewall License Annual", 2000, 6000),
        ("IT Support Monthly Retainer", 3000, 8000),
        ("Cisco IP Phone 8841", 600, 1200),
        ("Rack Cabinet 42U", 1500, 3000),
    ],
    "office": [
        ("A4 Copy Paper 80gsm (Box x5)", 60, 120),
        ("Ballpoint Pens Blue (Box x50)", 20, 50),
        ("Stapler Heavy Duty + Staples", 40, 90),
        ("Whiteboard Markers (12 Colors)", 15, 40),
        ("Printer Toner HP LaserJet", 150, 350),
        ("File Folders Suspension (Box x50)", 40, 90),
        ("Shredder Cross-Cut Office", 400, 900),
        ("Desk Organizer Set", 60, 150),
        ("Sticky Notes (Pack x12)", 10, 30),
        ("Laminator A4 (Unit)", 200, 500),
    ],
    "logistics": [
        ("Freight Riyadh to Jeddah Full Truck", 1500, 3000),
        ("Freight Riyadh to Dammam Half Truck", 700, 1500),
        ("Cold Chain Transport Medical Cargo", 2000, 5000),
        ("Warehousing Monthly 200sqm", 1500, 3500),
        ("Last-Mile Delivery Urban (per drop)", 50, 120),
        ("Packaging & Palletization (per pallet)", 80, 200),
        ("Express Courier Domestic (per kg)", 15, 40),
        ("Import Customs Clearance (per shipment)", 800, 2000),
    ],
    "facilities": [
        ("Deep Cleaning Service (per floor)", 500, 1500),
        ("Security Guard Monthly (per post)", 2000, 4000),
        ("HVAC Maintenance Contract Annual", 5000, 15000),
        ("Pest Control Treatment (per visit)", 300, 800),
        ("Elevator Maintenance Monthly", 1000, 3000),
        ("Generator Fuel Monthly (per liter)", 2, 5),
        ("Parking Management System", 8000, 20000),
        ("Fire Safety Inspection (annual)", 1500, 4000),
    ],
}

CATEGORIES = list(ITEM_POOLS.keys())

def random_date(start_year=2025):
    start = datetime(start_year, 1, 1)
    end = datetime(start_year, 12, 31)
    return start + timedelta(days=random.randint(0, (end - start).days))

def draw_invoice(inv):
    filename = os.path.join(OUTPUT_DIR, f"{inv['number']}.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    w, h = A4
    MARGIN = 10 * mm
    COL_DESC  = MARGIN + 5*mm
    COL_QTY   = 105 * mm
    COL_UNIT  = 125 * mm
    COL_AMT   = 158 * mm
    COL_RIGHT = w - MARGIN
    ROW_H     = 9  * mm
    HEADER_H  = 8  * mm

    # Header
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(0, h - 58*mm, w, 58*mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(15*mm, h - 17*mm, inv["vendor"])
    c.setFont("Amiri-Bold", 13)
    c.drawString(15*mm, h - 27*mm, ar(inv["vendor_ar"]))
    c.setFont("Helvetica", 8)
    c.drawString(15*mm, h - 36*mm, f"VAT Registration No: {inv['vat']}")
    c.drawString(15*mm, h - 43*mm, "Tel: +966 11 000 0000  |  info@company.com.sa")
    c.setFont("Amiri", 8)
    c.drawString(15*mm, h - 50*mm, ar("المملكة العربية السعودية | Kingdom of Saudi Arabia"))
    c.setFillColor(colors.HexColor("#f0a500"))
    c.setFont("Helvetica-Bold", 30)
    c.drawRightString(COL_RIGHT, h - 22*mm, "INVOICE")
    c.setFont("Amiri-Bold", 13)
    c.drawRightString(COL_RIGHT, h - 31*mm, ar("فاتورة ضريبية"))
    c.setFillColor(colors.white)
    c.setFont("Helvetica", 9)
    c.drawRightString(COL_RIGHT, h - 39*mm, f"Invoice No: {inv['number']}")
    c.drawRightString(COL_RIGHT, h - 46*mm, f"Date: {inv['date']}   |   Due: {inv['due']}")
    c.drawRightString(COL_RIGHT, h - 53*mm, f"PO Ref: {inv['po']}")

    # Bill To
    c.setFillColor(colors.HexColor("#eef3f8"))
    c.rect(MARGIN, h - 80*mm, w - 2*MARGIN, 19*mm, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.setFont("Helvetica-Bold", 9)
    c.drawString(15*mm, h - 64*mm, "BILL TO:")
    c.setFont("Amiri-Bold", 9)
    c.drawRightString(COL_RIGHT, h - 64*mm, ar("الفاتورة إلى:"))
    c.setFillColor(colors.HexColor("#222222"))
    c.setFont("Helvetica", 9)
    c.drawString(15*mm, h - 71*mm, "Bupa Arabia for Cooperative Insurance Co.")
    c.drawString(15*mm, h - 77*mm, "VAT No: 300000458310003  |  P.O. Box 31445, Riyadh 11497, KSA")

    # Table header
    y = h - 87*mm
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(MARGIN, y - HEADER_H, w - 2*MARGIN, HEADER_H, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(COL_DESC,  y - 5.5*mm, "Description")
    c.drawString(COL_QTY,   y - 5.5*mm, "Qty")
    c.drawString(COL_UNIT,  y - 5.5*mm, "Unit Price (SAR)")
    c.drawString(COL_AMT,   y - 5.5*mm, "Amount (SAR)")

    # Items
    y -= HEADER_H
    subtotal = 0
    for i, (desc, qty, unit) in enumerate(inv["items"]):
        ry = y - (i + 1) * ROW_H
        if i % 2 == 0:
            c.setFillColor(colors.HexColor("#f7fafd"))
            c.rect(MARGIN, ry, w - 2*MARGIN, ROW_H, fill=1, stroke=0)
        line_total = round(qty * unit, 2)
        subtotal += line_total
        c.setFillColor(colors.HexColor("#222222"))
        c.setFont("Helvetica", 8.5)
        c.drawString(COL_DESC, ry + 3*mm, desc)
        c.drawString(COL_QTY,  ry + 3*mm, str(qty))
        c.drawString(COL_UNIT, ry + 3*mm, f"{unit:,.2f}")
        c.drawString(COL_AMT,  ry + 3*mm, f"{line_total:,.2f}")
        c.setStrokeColor(colors.HexColor("#dce8f0"))
        c.setLineWidth(0.3)
        c.line(MARGIN, ry, w - MARGIN, ry)

    subtotal = round(subtotal, 2)
    vat = round(subtotal * 0.15, 2)
    total = round(subtotal + vat, 2)

    # Totals
    ty = y - (len(inv["items"]) + 1) * ROW_H - 4*mm
    box_x = 115*mm
    box_w = w - box_x - MARGIN
    c.setFillColor(colors.HexColor("#f0f5fa"))
    c.setStrokeColor(colors.HexColor("#1a3c5e"))
    c.setLineWidth(0.4)
    c.rect(box_x, ty - 20*mm, box_w, 20*mm, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#333333"))
    c.setFont("Helvetica", 9)
    c.drawString(box_x + 3*mm, ty -  7*mm, "Subtotal:")
    c.drawRightString(box_x + box_w - 3*mm, ty -  7*mm, f"SAR {subtotal:,.2f}")
    c.drawString(box_x + 3*mm, ty - 15*mm, "VAT (15%):")
    c.drawRightString(box_x + box_w - 3*mm, ty - 15*mm, f"SAR {vat:,.2f}")
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(box_x, ty - 31*mm, box_w, 10*mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawString(box_x + 3*mm, ty - 25*mm, "TOTAL DUE:")
    c.drawRightString(box_x + box_w - 3*mm, ty - 25*mm, f"SAR {total:,.2f}")

    # Payment notes
    c.setFillColor(colors.HexColor("#444444"))
    c.setFont("Helvetica-Bold", 8)
    c.drawString(15*mm, ty - 7*mm, "Payment Terms:")
    c.setFont("Helvetica", 8)
    c.drawString(15*mm, ty - 13*mm, "Payment due within 30 days of invoice date.")
    c.drawString(15*mm, ty - 19*mm, "Bank: Al Rajhi Bank  |  IBAN: SA03 8000 0000 6080 1016 7519")
    c.drawString(15*mm, ty - 25*mm, f"Account: {inv['vendor']}")

    # Footer
    c.setFillColor(colors.HexColor("#1a3c5e"))
    c.rect(0, 0, w, 14*mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica", 7.5)
    c.drawCentredString(w/2, 9*mm, "This is a computer-generated tax invoice per ZATCA e-invoicing regulations (FATOORAH).")
    c.setFont("Amiri", 8)
    c.drawCentredString(w/2, 4*mm, ar("فاتورة ضريبية إلكترونية وفقاً لأنظمة هيئة الزكاة والضريبة والجمارك"))

    c.save()

def generate_all():
    # Clear existing input files
    for f in os.listdir(OUTPUT_DIR):
        if f.endswith(".pdf"):
            os.remove(os.path.join(OUTPUT_DIR, f))
    print("Cleared existing invoices.")

    invoice_num = 1
    inv_date = datetime(2025, 1, 1)

    for i in range(50):
        vendor = random.choice(VENDORS)
        category = random.choice(CATEGORIES)
        items_pool = ITEM_POOLS[category]
        num_items = random.randint(3, 7)
        selected = random.sample(items_pool, min(num_items, len(items_pool)))
        items = []
        for desc, min_price, max_price in selected:
            qty = random.randint(1, 20)
            unit = round(random.uniform(min_price, max_price), 2)
            items.append((desc, qty, unit))

        inv_date = inv_date + timedelta(days=random.randint(1, 8))
        due_date = inv_date + timedelta(days=30)

        inv = {
            "number": f"INV-2025-{invoice_num:03d}",
            "vendor": vendor[0],
            "vendor_ar": vendor[1],
            "vat": vendor[2],
            "date": inv_date.strftime("%Y-%m-%d"),
            "due": due_date.strftime("%Y-%m-%d"),
            "po": f"PO-BUPA-{4400 + invoice_num}",
            "items": items,
        }
        draw_invoice(inv)
        print(f"Created: {inv['number']} | {vendor[0]} | {len(items)} items")
        invoice_num += 1

    # Create 3 realistic-looking but unreadable invoice files
    # Named to appear as real invoices but with bad content
    corrupt_invoices = [
        ("INV-2025-017.pdf", b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\nxref\n0 0\ntrailer\n<< >>\n%%EOF truncated"),
        ("INV-2025-031.pdf", b"%PDF-1.6\n%%Distiller corrupted stream\x00\x00\xFF\xFE\x00\x01"),
        ("INV-2025-044.pdf", b"%PDF-1.4\nstream\nBT /F1 12 Tf (Invoice) Tj ET\nendstream"),
    ]
    for fname, content in corrupt_invoices:
        corrupt_path = os.path.join(OUTPUT_DIR, fname)
        with open(corrupt_path, "wb") as f:
            f.write(content)
        print(f"Created problematic file: {fname}")

    print(f"\nDone. 50 valid invoices + 3 corrupt files in: {OUTPUT_DIR}")

generate_all()