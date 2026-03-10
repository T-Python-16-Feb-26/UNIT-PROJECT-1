# HealthScan CLI
### Automated Blood Test Interpretation & Health Tracking

HealthScan CLI is a Python-based tool that extracts medical markers from PDF or image reports and evaluates them against clinical reference ranges.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Features

- Parses text from PDF, JPG, PNG reports using pdfplumber and Tesseract OCR
- Adjusts thresholds based on Age Group (Child, Teen, Adult, Senior) and Gender
- Compare current results with past reports to track health trends
- Local JSON storage with SHA-256 password hashing
- Recursive file scanning to find reports across sub-folders
- Color-coded terminal output for easy reading

## Project Structure

```
HealthScan/
├── main.py                  # Main Application Entry Point
├── data/
│   └── health_ranges.py     # Reference Database (WHO/Mayo Clinic)
├── models/
│   ├── user.py              # User Authentication & Data Models
│   └── report.py            # Report Storage
├── modules/
│   ├── report_reader.py     # OCR & File Parsing
│   ├── health_analyzer.py   # Medical Classification Engine
│   ├── alerts.py            # Health Notification System
│   └── history_manager.py   # Historical Comparison
├── utils/
│   ├── colors.py            # Terminal UI Styling (ANSI)
│   ├── file_handler.py      # OS Operations & Recursive Scans
│   ├── parser.py            # Regex-based Data Extraction
│   └── validators.py        # Input Verification
└── user_data/               # Auto-generated JSON Database
```

## Medical Sources

Reference ranges based on Mayo Clinic, WHO, ADA, Cleveland Clinic.
Ranges may vary between labs — this tool is for awareness, not diagnosis.