import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import os

OUTPUT_PATH = r"D:\Projects\uipath-invoice-bot\Output\InvoiceData.xlsx"
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Extracted Invoices"

headers = [
    "Invoice Number",
    "Vendor Name",
    "Invoice Date",
    "Due Date",
    "PO Reference",
    "VAT Number",
    "Subtotal (SAR)",
    "VAT Amount (SAR)",
    "Total Due (SAR)",
    "Source File",
    "Processed At",
    "Status"
]

header_fill = PatternFill("solid", fgColor="1a3c5e")
header_font = Font(bold=True, color="FFFFFF", size=10)

for col, header in enumerate(headers, start=1):
    cell = ws.cell(row=1, column=col, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center")

col_widths = [18, 35, 14, 14, 16, 20, 16, 16, 16, 22, 20, 12]
for i, width in enumerate(col_widths, start=1):
    ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = width

ws.row_dimensions[1].height = 20
ws.freeze_panes = "A2"

wb.save(OUTPUT_PATH)
print(f"Output file created: {OUTPUT_PATH}")