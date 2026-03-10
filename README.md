# Tuwaiq Smart Path

## Project Description
Tuwaiq Smart Path is a simple command-line system designed to help students track their learning progress during the Tuwaiq Academy bootcamp.  
The system allows students to complete weekly challenges, earn points, and monitor their skill development. Trainers can also view student rankings and performance.

## Problem
Many students find it difficult to track their learning progress or understand their current skill level during intensive programming bootcamps. Trainers also need an easy way to monitor student performance.

## Solution
This project provides a simple platform where students can:
- Log in to the system
- Complete weekly challenges
- Earn points
- View their ranking
- Generate performance reports

Trainers can also monitor student progress and view the leaderboard.

## Features
- User authentication (Student / Trainer)
- Weekly programming challenges
- Leaderboard ranking system
- Student dashboard to view skills progress
- Generate reports for students

## Technologies Used
- Python
- JSON (for data storage)
- Plotly (for dashboard visualization)
- FPDF (for generating reports)

## Project Structure

TUWAIT_SMART_PATH
│
├── main.py
├── students.json
└── core
  ├── auth.py
  ├── challenges.py
  ├── leaderboard.py
  ├── reports.py
  └── dashboard.py

## How to Run the Project

1. Create a virtual environment

python -m venv venv

2. Activate the virtual environment

venv\Scripts\activate

3. Install required libraries

pip install matplotlib plotly fpdf

4. Run the project

python main.py

## Future Improvements
- Add graphical user interface (GUI)
- Connect to a real database instead of JSON
- Add more challenges and skill tracking features

## Author
Developed as part of the Tuwaiq Academy training program.

