# Scholarship Eligibility Checker
**Python Programming Hackathon | A.Y. 2026-27**

## Problem
Students can miss scholarship opportunities because eligibility rules, income limits, marks requirements and deadlines are spread across different scheme pages.

## What this project does
- Reads scholarship rules from `scholarships.json` (JSON data).
- Accepts a student's state, category, annual family income and marks percentage.
- Checks all rules and displays matching scholarships.
- Sorts eligible schemes by amount (highest first).
- Displays each scheme's deadline.
- Saves each check to `saved_checks.json` and a spreadsheet-friendly `saved_checks.csv`.

## Run the project
1. Install Python 3.10 or newer.
2. Open this folder in VS Code or a terminal.
3. Run: `python app.py`
4. Choose option 1 and enter the student details.
5. Choose option 2 to view saved checks.

No external package is required for the main checker.

## Important demo-data notice
The entries in `scholarships.json` are **illustrative demo records**, not verified government scholarship schemes. The amounts, rules and deadlines are sample values used to demonstrate the program. Replace them with current verified information from the official National Scholarship Portal (NSP) and relevant state portals before using this for real applications. This program gives a rule-based match, not an official approval.

## JSON rule format
Each scheme contains:
- `name`: display name
- `states`: allowed states; empty list means all states
- `categories`: allowed categories; empty list means all categories
- `max_family_income`: maximum annual family income in rupees
- `min_marks`: minimum marks percentage
- `amount`: displayed scholarship amount in rupees
- `deadline`: application deadline in YYYY-MM-DD format
- `description`: short explanation

## Future scope
- Add a verified NSP scheme import/scraper with permission and respectful request limits.
- Add a web interface, language support, reminders and official application links.
- Add more eligibility fields such as course, year of study, gender where relevant, disability status and institution type, based only on verified scheme rules.
