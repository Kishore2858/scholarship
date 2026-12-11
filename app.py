"""
Scholarship Eligibility Checker
Python Programming Hackathon | A.Y. 2026-27

Run: python app.py
The included scholarship records are DEMO DATA for testing only.
Verify current rules and deadlines on the official scholarship portal before applying.
"""
import json
import csv
from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).parent
RULES_FILE = BASE_DIR / "scholarships.json"
CHECKS_FILE = BASE_DIR / "saved_checks.json"
RATE_FILE = BASE_DIR / "saved_checks.csv"

def load_scholarships():
    with RULES_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)

def load_saved_checks():
    if not CHECKS_FILE.exists():
        return []
    try:
        return json.loads(CHECKS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []

def save_check(student, eligible):
    records = load_saved_checks()
    records.append({
        "checked_on": date.today().isoformat(),
        "student": student,
        "eligible_scholarships": eligible
    })
    CHECKS_FILE.write_text(json.dumps(records, indent=4), encoding="utf-8")
    # Also maintain a simple spreadsheet-friendly CSV file.
    with RATE_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["checked_on", "student_name", "scholarship", "amount", "deadline"])
        for record in records:
            for item in record["eligible_scholarships"]:
                writer.writerow([
                    record["checked_on"], record["student"]["name"],
                    item["name"], item["amount"], item["deadline"]
                ])

def get_student_details():
    print("\n--- ENTER STUDENT DETAILS ---")
    name = input("Student name: ").strip()
    state = input("State (example: Telangana): ").strip().title()
    category = input("Category (General / OBC / SC / ST / EWS): ").strip().upper()
    income = float(input("Annual family income in rupees: ").strip())
    marks = float(input("Previous exam percentage (0-100): ").strip())
    return {
        "name": name,
        "state": state,
        "category": category,
        "annual_income": income,
        "marks_percentage": marks
    }

def check_eligibility(student, scholarships):
    eligible = []
    for scheme in scholarships:
        state_ok = (not scheme["states"] or student["state"] in scheme["states"])
        category_ok = (not scheme["categories"] or student["category"] in scheme["categories"])
        income_ok = student["annual_income"] <= scheme["max_family_income"]
        marks_ok = student["marks_percentage"] >= scheme["min_marks"]
        if state_ok and category_ok and income_ok and marks_ok:
            eligible.append({
                "name": scheme["name"],
                "amount": scheme["amount"],
                "deadline": scheme["deadline"],
                "description": scheme["description"]
            })
    return sorted(eligible, key=lambda item: item["amount"], reverse=True)

def display_results(student, eligible):
    print("\n" + "=" * 64)
    print("SCHOLARSHIP ELIGIBILITY REPORT")
    print("=" * 64)
    print(f"Student : {student['name']}")
    print(f"State   : {student['state']} | Category: {student['category']}")
    print(f"Income  : Rs. {student['annual_income']:,.0f}")
    print(f"Marks   : {student['marks_percentage']:.1f}%")
    print("-" * 64)
    if not eligible:
        print("No matching demo scholarships found.")
        print("Try checking the details or adding verified schemes to scholarships.json.")
    else:
        print(f"Eligible scholarships found: {len(eligible)}")
        print("Sorted by scholarship amount (highest first):\n")
        for number, item in enumerate(eligible, start=1):
            print(f"{number}. {item['name']}")
            print(f"   Amount: Rs. {item['amount']:,} | Deadline: {item['deadline']}")
            print(f"   Note: {item['description']}\n")
    print("=" * 64)

def show_saved_checks():
    records = load_saved_checks()
    if not records:
        print("\nNo saved checks yet. Run an eligibility check first.")
        return
    print("\n--- SAVED ELIGIBILITY CHECKS ---")
    for index, record in enumerate(records, start=1):
        print(f"{index}. {record['student']['name']} | {record['checked_on']} | "
              f"{len(record['eligible_scholarships'])} eligible scheme(s)")

def main():
    scholarships = load_scholarships()
    while True:
        print("\n========== SCHOLARSHIP ELIGIBILITY CHECKER ==========")
        print("1. Check scholarship eligibility")
        print("2. View saved checks")
        print("3. View all demo scholarship rules")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            try:
                student = get_student_details()
                if not student["name"] or not student["state"]:
                    print("Name and state cannot be empty.")
                    continue
                if not 0 <= student["marks_percentage"] <= 100 or student["annual_income"] < 0:
                    print("Please enter valid income and marks.")
                    continue
                eligible = check_eligibility(student, scholarships)
                display_results(student, eligible)
                save_check(student, eligible)
                print("Your check has been saved in saved_checks.json and saved_checks.csv.")
            except ValueError:
                print("Invalid input. Enter numbers for income and marks.")
        elif choice == "2":
            show_saved_checks()
        elif choice == "3":
            print("\n--- DEMO SCHOLARSHIP RULES ---")
            for scheme in scholarships:
                print(f"- {scheme['name']} | Rs. {scheme['amount']:,} | Deadline: {scheme['deadline']}")
        elif choice == "4":
            print("Thank you for using Scholarship Eligibility Checker!")
            break
        else:
            print("Invalid choice. Select 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
