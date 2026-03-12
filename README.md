🩺 HealthScan CLI — Automated Medical Report Analyzer & Health Tracking System
An intelligent Python-based CLI application designed to transform unstructured medical lab results (images or PDFs) into an organized, actionable health dashboard. The system analyzes values against global clinical standards, personalized to the user's age and gender.

🚀 Key Features & User Stories
As a user of this system, I can:

Secure My Data: Create a private account protected by SHA-256 password hashing to ensure the total confidentiality of my medical records.

Automated Processing (OCR): Upload image or PDF files for the system to automatically extract results using Tesseract OCR and pdfplumber, eliminating the need for manual data entry.

Clinical Analysis: Receive immediate classification for every result—Normal, Low, High, or Critical—driven by a robust medical reference database.

Visual Interpretation: View a dynamic, color-coded visual scale that precisely illustrates where my result falls within the clinical normal range.

Smart Health Alerts: Get instant insights and brief explanations for abnormal values to better understand potential health implications.

Trend Tracking: Automatically compare the two most recent reports to visualize health improvements or identify areas needing attention.

🛠️ Technical Architecture
The project follows a Modular Architecture to ensure high scalability and easy maintainability:

Models: Handles user profiles and report objects, utilizing local JSON storage for a lightweight, serverless database.

Extraction Engine (OCR & Parser): A sophisticated engine utilizing flexible Regular Expressions (Regex) to handle diverse laboratory formats and table layouts.

Validation Layer: A strict validation system ensuring data integrity by preventing illogical inputs, such as negative ages or missing critical values.

UI/UX: A vibrant CLI interface featuring typewriter effects, ANSI colors, and custom-drawn progress bars for an engaging user experience.

📂 Project Structure
Plaintext
HealthScan/
├── main.py                  # Main Application Entry Point
├── data/
│   └── health_ranges.py     # Reference Database (WHO/Mayo Clinic)
├── models/
│   ├── user.py              # User Authentication & Data Models
│   └── report.py            # Report Logic & Storage
├── modules/
│   ├── report_reader.py     # OCR & File Extraction
│   ├── health_analyzer.py   # Medical Classification Engine
│   ├── alerts.py            # Health Notification System
│   └── history_manager.py   # Historical Comparison & Trends
├── utils/
│   ├── colors.py            # Terminal UI Styling (ANSI)
│   ├── file_handler.py      # OS Operations & File Discovery
│   ├── parser.py            # Smart Data Extraction Engine
│   └── validators.py        # Input Verification
└── user_data/               # Auto-generated JSON Database
🔍 Technical Challenges & Solutions
One of the primary challenges during development was the extreme variation in report formats across different laboratories. Some layouts place the numeric value after the test name, while others place it before or in adjacent rows.

The Solution: I engineered a Smart Parser utilizing Context-Aware Look-Around Logic. Instead of searching for values at fixed positions, the system scans the surrounding context of a detected medical alias. This allows the program to correctly associate names with values regardless of the table’s complexity or text orientation, ensuring high extraction accuracy across various laboratory sources.

⚠️ Medical Disclaimer
This application is for personal tracking and educational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment . Always consult with a licensed physician regarding your health results and medical decisions