# UiPath Invoice Processing Bot
### Automated AP Invoice Extraction & Reporting | Simulated for Bupa Arabia

---

## Overview

This project is a **Robotic Process Automation (RPA) proof-of-concept** built with **UiPath Studio**, simulating a real-world Accounts Payable automation need at **Bupa Arabia for Cooperative Insurance Co.** — one of Saudi Arabia's largest health insurance providers.

The bot automates the end-to-end extraction of structured financial data from unstructured vendor PDF invoices, validates each transaction, and compiles a clean audit-ready Excel report — replacing a process that would otherwise require manual data entry by AP staff.

> **Note:** This is a personal portfolio simulation. All vendor names, VAT numbers, invoice amounts, and PO references are synthetically generated for demonstration purposes. No real Bupa Arabia financial data is used.

---

## Business Problem

Bupa Arabia's Accounts Payable and Procurement departments receive hundreds of vendor invoices monthly from suppliers across medical supplies, IT, logistics, facilities, and office services. Each invoice must be:

- Manually opened and reviewed
- Key fields extracted (Invoice No., Vendor, VAT No., Amounts, Dates)
- Entered into an internal ERP or tracking spreadsheet
- Validated against PO references
- Filed and timestamped for audit purposes

This manual process is:
- **Time-consuming** — averaging 4–6 minutes per invoice
- **Error-prone** — manual keying introduces data entry mistakes
- **Unscalable** — volume spikes (end of quarter, Ramadan procurement) create backlogs
- **Non-auditable** — no automatic processing log or failure tracking

---

## Solution

An RPA bot built in **UiPath Studio** that:

1. Monitors a designated Input folder for incoming PDF invoices
2. Reads and extracts text from each PDF automatically
3. Uses **regex pattern matching** to extract 9 structured data fields per invoice
4. Builds a structured DataTable in memory
5. Writes all extracted data to a formatted **Excel report** with timestamps
6. Handles failures gracefully — corrupted or unreadable files are logged as FAILED without crashing
7. Outputs a **processing summary** (Total / Success / Failed) at the end of each run

---

## Target Departments

| Department | Use Case |
|---|---|
| **Accounts Payable** | Eliminate manual invoice data entry, reduce processing time |
| **Procurement** | Validate PO references against received invoices automatically |
| **Finance** | Generate audit-ready extraction logs with timestamps |
| **Compliance** | Ensure ZATCA VAT number capture for all vendor transactions |
| **IT / Automation CoE** | Template for scaling RPA across other document workflows |

---

## Demo

▶️ [Watch the bot in action on YouTube](https://youtu.be/kfVrCwo4u1w) 

The demo shows the bot processing **50 real-format vendor invoices** (ZATCA-compliant layout, Arabic/English bilingual, SAR amounts with 15% VAT) plus **3 intentionally corrupted files** to demonstrate live error handling and recovery.

**Demo highlights:**
- Bot loops through 53 PDF files automatically
- Extracts 9 fields per invoice using regex
- Logs each result to the Output panel in real time
- Writes all 53 rows to Excel (50 Success + 3 Failed)
- Prints final summary: `Total: 53 | Success: 50 | Failed: 3`
- Total processing time: ~53 seconds for 53 invoices

---

## Extracted Fields

| Field | Source in PDF | Example Value |
|---|---|---|
| Invoice Number | Header | INV-2025-001 |
| Vendor Name | Header first line | Al Noor Medical Supplies Co. |
| Invoice Date | Header metadata | 2025-01-15 |
| Due Date | Header metadata | 2025-02-15 |
| PO Reference | Header metadata | PO-BUPA-4421 |
| VAT Number | Header | 310122445600003 |
| Subtotal (SAR) | Totals section | 5,105.00 |
| VAT Amount (SAR) | Totals section | 765.75 |
| Total Due (SAR) | Totals section | 5,870.75 |

---

## Project Structure
``` bash
uipath-invoice-bot/
├── Input/                        # PDF invoices (bot reads from here)
├── Output/
│   └── InvoiceData.xlsx          # Extracted data report (bot writes here)
├── Scripts/
│   ├── generate_invoices.py      # Generates 5 sample invoices
│   ├── generate_bulk_invoices.py # Generates 50 invoices + 3 corrupt files
│   ├── create_output.py          # Creates formatted Excel output file
│   ├── Amiri-Regular.ttf         # Arabic font
│   └── Amiri-Bold.ttf            # Arabic font bold
├── UiPath/
│   └── InvoiceBot/
│       ├── Main.xaml             # Main bot workflow
│       └── project.json          # UiPath project config
├── bot_in_action_demo.mp4        # Demo recording
├── requirements.txt              # Python dependencies
└── README.md
```
---

## Bot Workflow
``` bash
START
│
├── Initialize DataTable (12 columns)
│
├── For Each PDF in Input folder
│     │
│     ├── [Try]
│     │     ├── Read PDF Text
│     │     ├── Extract 9 fields via Regex
│     │     ├── Add row to DataTable (Status: Success)
│     │     ├── Increment success counter
│     │     └── Delay 1 second
│     │
│     └── [Catch: System.Exception]
│           ├── Log error to Output panel
│           ├── Add row to DataTable (Status: FAILED)
│           └── Increment fail counter
│
├── Write DataTable to Excel
│
└── Log Summary: Total | Success | Failed
```
---

## Technical Stack

| Component | Technology |
|---|---|
| RPA Platform | UiPath Studio (Community Edition) |
| Language | VB.NET (UiPath expressions) |
| PDF Reading | UiPath.PDF.Activities |
| Data Extraction | System.Text.RegularExpressions |
| Excel Output | UiPath.Excel.Activities |
| Invoice Generation | Python 3.11 + ReportLab + Amiri font |
| Arabic Support | arabic-reshaper + python-bidi |
| Environment | Conda virtual environment |

---

## Setup & Run

### Prerequisites
- UiPath Studio (Community Edition)
- Python 3.11+ with Conda
- Microsoft Excel

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/uipath-invoice-bot.git
cd uipath-invoice-bot
```

### 2. Set up Python environment
```bash
conda create -n uipath-invoice-bot python=3.11 -y
conda activate uipath-invoice-bot
pip install -r requirements.txt
```

### 3. Generate sample invoices
```bash
cd Scripts
python generate_bulk_invoices.py
```

### 4. Create the output Excel file
```bash
python create_output.py
```

### 5. Open and run the bot
- Open UiPath Studio
- Open `UiPath/InvoiceBot/Main.xaml`
- Install required packages (UiPath.PDF.Activities, UiPath.Excel.Activities)
- Press F5 to run

---

## Results

After a full run against 53 invoices:

| Metric | Value |
|---|---|
| Total invoices processed | 53 |
| Successfully extracted | 50 |
| Failed (corrupted files) | 3 |
| Fields extracted per invoice | 9 |
| Processing time | ~53 seconds |
| Manual time equivalent | ~3.5 hours |
| **Time saved per batch** | **~3.4 hours** |

---

## Resume Bullet

> *"Developed a UiPath RPA bot simulating an Accounts Payable automation workflow for Bupa Arabia — processing 50+ vendor PDF invoices per batch, extracting 9 structured fields per document using regex, writing results to Excel with full error handling and audit logging, reducing manual data entry time by an estimated 85%."*

---

## Author

**Mohammed Al-Ateegi** — AI & Automation Graduate  
Passionate about intelligent process automation, agentic AI, and enterprise RPA.  

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mohammed%20Al--Ateegi-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/mohammed-alateegi-2853b3248/)
[![GitHub](https://img.shields.io/badge/GitHub-M--AlAteegi-181717?style=flat&logo=github)](https://github.com/M-AlAteegi)
[![Email](https://img.shields.io/badge/Email-m7mdateegi%40gmail.com-D14836?style=flat&logo=gmail)](mailto:m7mdateegi@gmail.com)
