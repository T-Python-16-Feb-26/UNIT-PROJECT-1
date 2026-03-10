# Quran Memorizer

A comprehensive command-line application designed to assist with Quran memorization (Hifz) through structured progress tracking, personalized recommendations, and teacher-student interaction.

## Overview

Quran Memorizer is an interactive CLI tool that helps students memorize the Holy Quran systematically. The application supports two user types:

- **Students**: Can browse surahs, mark verses as memorized, track their progress, and receive personalized recommendations for review
- **Teachers**: Can manage students, assign review tasks, and monitor memorization progress

The application uses the Hafs Smart v8 Quran text data and provides a user-friendly interface with colored output for better readability.

## Features

### For Students
- 📖 Browse and view all 114 surahs of the Quran
- ✅ Mark specific ayahs (verses) as memorized
- 📊 View detailed memorization progress reports
- 🎯 Receive personalized review recommendations
- 🔐 Secure login system

### For Teachers
- 👥 View list of all registered students
- 📝 Assign specific surah portions for review
- 👨‍🏫 Administrative oversight of student progress

### Technical Features
- 🏗️ Modular architecture with separate packages for Quran, users, and progress tracking
- 🎨 Colored CLI interface using Colorama
- 🌍 Proper Arabic text rendering with bidirectional support
- 💾 JSON-based data storage for persistence
- 🔧 Environment variable configuration support

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd UNIT-PROJECT-1
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

1. Ensure you're in the project directory with the virtual environment activated
2. Run the main application:
   ```bash
   python main.py
   ```

### Student Workflow

1. Select "Student" from the main menu
2. Enter your username and password
3. Choose from the following options:
   - **Surah List**: View all available surahs
   - **View Surah**: Display the text of a specific surah
   - **Mark Memorized**: Mark ayahs as memorized
   - **View Progress**: Check your memorization statistics
   - **View Review**: Get personalized recommendations

### Teacher Workflow

1. Select "Teacher" from the main menu
2. Enter your username and password
3. Choose from the following options:
   - **Student List**: View all registered students
   - **Assign Review**: Assign specific surah portions for student review

### Example Usage

```
Quran Memorizer
1. Student
2. Teacher
3. Exit
Select user: 1
Username: student1
Password: *****

Student Menu
1. Surah List
2. View Surah
3. Mark Memorized
4. View Progress
5. View Review
6. Log out
Option: 1
```

## Project Structure

```
UNIT-PROJECT-1/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── core/
│   └── utils.py           # Utility functions
├── data/
│   ├── hafs_smart_v8.json # Quran text data
│   ├── students.json      # Student user data
│   ├── progress.json      # Memorization progress
│   └── reviews.json       # Review assignments
├── progress/
│   ├── __init__.py
│   ├── tracker.py         # Progress tracking functionality
│   └── recommender.py     # Recommendation system
├── quran/
│   ├── __init__.py
│   └── surah.py           # Quran data handling
└── users/
    ├── __init__.py
    ├── student.py         # Student user class
    └── admin.py           # Teacher/Admin user class
```

## Dependencies

- `colorama`: For colored terminal output
- `arabic-reshaper`: For proper Arabic text rendering
- `python-bidi`: For bidirectional text support
- `python-dotenv`: For environment variable management

## Author

Developed as a university project demonstrating Python programming skills, modular code organization, and CLI application development.
