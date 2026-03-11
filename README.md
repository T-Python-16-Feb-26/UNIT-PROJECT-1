🩸 HealthScan CLI
Automated Medical Report Analyzer & Health Tracking System
HealthScan CLI is a comprehensive Python application designed to empower individuals by demystifying their medical lab results. It transforms unstructured data from printed reports (images) or digital files (PDFs) into an organized, actionable health dashboard, analyzing values against global clinical standards based on the user's age and gender.

One-Sentence Value: An intelligent system that extracts medical data from unstructured reports and converts it into an interactive dashboard for tracking health trends over time.

🚀 Key Features & User Stories
As a user of this system, I can:

Secure My Data: Create a private account protected by SHA-256 password hashing to ensure the confidentiality of my medical records.

Automated Processing (OCR): Upload images or PDF files for the system to automatically extract results using Tesseract OCR and pdfplumber, eliminating tedious manual entry.

Clinical Analysis: Receive an immediate classification for every result—Normal, Low, High, or Critical—based on a robust medical reference database.

Visual Interpretation: View a dynamic, color-coded visual scale that precisely illustrates where my result falls within the clinical normal range.

Smart Health Alerts: Get instant insights and brief explanations for abnormal values to better understand their potential health implications.

Trend Tracking: Automatically compare my two most recent reports to visualize health improvements or identify areas needing attention.

🛠️ Technical Architecture
The project is built using a Modular Architecture to ensure scalability and maintainability:

Models: Handles user profiles and report objects, utilizing local JSON storage for a lightweight yet flexible database.

Engine (OCR & Parser): A data extraction engine that leverages flexible Regular Expressions (Regex) to handle various laboratory formats, including complex layouts like the "Ayenati" reports.

Validation Layer: A strict validation system that ensures data integrity by preventing illogical inputs (e.g., negative age or missing genders).

UI/UX: A vibrant CLI interface featuring typewriter effects, ANSI colors, and custom-drawn progress bars for an engaging user experience.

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

Setup & Usage
Initialize Virtual Environment:

Bash
python -m venv .venv
# Windows: .venv\Scripts\activate | Unix: source .venv/bin/activate
Install Dependencies:

Bash
pip install -r requirements.txt
Engine Requirements (OCR):
Ensure Tesseract OCR is installed on your system to enable image text extraction.

Run Application:

Bash
python main.py
🔍 Technical Challenges & Solutions
During development, a significant challenge was accurately parsing "Ayenati" (Health Holding Co.) reports where results often appear before the test name in the document. I engineered a sophisticated Smart Parser that utilizes a "Look Back" logic (_look_back); it scans the surrounding context of a detected medical alias to correctly associate it with its numeric value, regardless of the table's layout.

⚠️ Disclaimer
This application is for personal tracking and educational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult with a licensed physician regarding your health results.