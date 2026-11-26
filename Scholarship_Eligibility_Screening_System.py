"""
Scholarship Eligibility Screening System
Rule-based Python project based on the supplied project brief.

No external libraries, database, API, AI/ML, or recursion are used.
"""

from datetime import datetime

# Scholarship rules from the project brief
MIN_CGPA = 7.00
MIN_ATTENDANCE = 75.0
MAX_FAMILY_INCOME = 500000
MAX_BACKLOGS = 1
HIGH_CGPA = 8.50
HIGH_ATTENDANCE = 85.0
CONDITIONAL_CGPA = 6.75


# Sample applications (list of dictionaries)
students = [
    {
        "student_id": "AUBC24001",
        "name": "Rahul Sen",
        "programme": "B.Com",
        "semester": 4,
        "cgpa": 8.24,
        "attendance": 82.0,
        "family_income": 380000,
        "backlogs": 0,
        "category": "General",
        "extracurricular": True,
        "first_generation": False,
        "disability": False,
        "enrollment": "Active",
    },
    {
        "student_id": "AUBC24002",
        "name": "Priya Das",
        "programme": "BCA",
        "semester": 2,
        "cgpa": 9.10,
        "attendance": 92.0,
        "family_income": 250000,
        "backlogs": 0,
        "category": "OBC",
        "extracurricular": True,
        "first_generation": True,
        "disability": False,
        "enrollment": "Active",
    },
    {
        "student_id": "AUBC24003",
        "name": "Aman Roy",
        "programme": "BCA",
        "semester": 3,
        "cgpa": 6.85,
        "attendance": 80.0,
        "family_income": 420000,
        "backlogs": 0,
        "category": "SC",
        "extracurricular": False,
        "first_generation": False,
        "disability": False,
        "enrollment": "Active",
    },
    {
        "student_id": "AUBC24004",
        "name": "Neha Paul",
        "programme": "BBA",
        "semester": 1,
        "cgpa": 7.30,
        "attendance": 78.0,
        "family_income": 610000,
        "backlogs": 0,
        "category": "General",
        "extracurricular": False,
        "first_generation": False,
        "disability": False,
        "enrollment": "Active",
    },
]


def yes_no(value):
    """Convert a boolean value to a readable Yes/No string."""
    return "Yes" if value else "No"


def find_student(student_id):
    """Find a student by ID; return the dictionary or None."""
    student_id = student_id.strip().upper()
    for student in students:
        if student["student_id"].upper() == student_id:
            return student
    return None


def display_students():
    """Display all stored applications."""
    if not students:
        print("\nNo applications are stored.")
        return

    print("\n" + "=" * 88)
    print("ALL SCHOLARSHIP APPLICATIONS")
    print("=" * 88)
    for student in students:
        print(
            f'{student["student_id"]:<14} {student["name"]:<20} '
            f'{student["programme"]:<8} CGPA: {student["cgpa"]:.2f} '
            f'Attendance: {student["attendance"]:.1f}%'
        )


def validate_student(student):
    """Return (is_valid, list_of_errors) for one application."""
    errors = []

    if not student.get("student_id", "").strip():
        errors.append("Student ID cannot be blank.")
    if not student.get("name", "").strip():
        errors.append("Student name cannot be blank.")
    if not 0 <= student.get("cgpa", -1) <= 10:
        errors.append("CGPA must be between 0 and 10.")
    if not 0 <= student.get("attendance", -1) <= 100:
        errors.append("Attendance must be between 0 and 100.")
    if student.get("family_income", -1) < 0:
        errors.append("Family income cannot be negative.")
    if student.get("backlogs", -1) < 0:
        errors.append("Backlogs cannot be negative.")
    if student.get("semester", 0) < 1:
        errors.append("Semester must be at least 1.")
    if student.get("enrollment", "").strip().lower() not in ("active", "inactive"):
        errors.append("Enrollment status must be Active or Inactive.")

    return len(errors) == 0, errors


def check_academic_eligibility(student):
    return student["cgpa"] >= MIN_CGPA


def check_attendance_eligibility(student):
    return student["attendance"] >= MIN_ATTENDANCE


def check_income_eligibility(student):
    return student["family_income"] <= MAX_FAMILY_INCOME


def check_backlog_eligibility(student):
    return student["backlogs"] <= MAX_BACKLOGS


def check_enrollment(student):
    return student["enrollment"].strip().lower() == "active"


def get_condition_results(student):
    """Return a dictionary of mandatory screening results."""
    return {
        "Academic Requirement": check_academic_eligibility(student),
        "Attendance Requirement": check_attendance_eligibility(student),
        "Income Requirement": check_income_eligibility(student),
        "Backlog Requirement": check_backlog_eligibility(student),
        "Enrollment Requirement": check_enrollment(student),
    }


def calculate_score(student):
    """
    Calculate a transparent score out of 100.
    Academic: 40, attendance: 25, income: 20, backlog: 10,
    extracurricular: 5. This score ranks applicants; it does not
    replace the mandatory eligibility rules.
    """
    academic_score = (student["cgpa"] / 10) * 40
    attendance_score = (student["attendance"] / 100) * 25

    if student["family_income"] <= MAX_FAMILY_INCOME:
        income_score = 20
    else:
        income_score = max(
            0, 20 - ((student["family_income"] - MAX_FAMILY_INCOME) / 50000)
        )

    backlog_score = max(0, 10 - student["backlogs"] * 5)
    extracurricular_score = 5 if student["extracurricular"] else 0

    return round(academic_score + attendance_score + income_score
                 + backlog_score + extracurricular_score, 2)


def calculate_eligibility(student):
    """Set and return the student's screening result."""
    valid, errors = validate_student(student)
    if not valid:
        result = {
            "status": "Invalid Data",
            "score": 0,
            "checks": {},
            "reasons": errors,
        }
        student["screening_result"] = result
        return result

    checks = get_condition_results(student)
    mandatory_pass = all(checks.values())
    special_consideration = (
        student["first_generation"] or student["disability"]
    )

    if mandatory_pass and student["cgpa"] >= HIGH_CGPA \
            and student["attendance"] >= HIGH_ATTENDANCE:
        status = "Highly Eligible"
    elif mandatory_pass:
        status = "Eligible"
    elif (
        student["cgpa"] >= CONDITIONAL_CGPA
        and student["cgpa"] < MIN_CGPA
        and checks["Attendance Requirement"]
        and checks["Income Requirement"]
        and checks["Backlog Requirement"]
        and checks["Enrollment Requirement"]
    ):
        status = "Conditionally Eligible"
    else:
        status = "Not Eligible"

    score = calculate_score(student)
    reasons = []

    for criterion, passed in checks.items():
        reasons.append(f'{criterion}: {"PASS" if passed else "FAIL"}')

    if status == "Highly Eligible":
        reasons.append("Meets all mandatory rules and the high-merit criteria.")
    elif status == "Eligible":
        reasons.append("Meets all mandatory scholarship conditions.")
    elif status == "Conditionally Eligible":
        reasons.append(
            "CGPA is marginally below 7.00 (but at least 6.75); "
            "all other mandatory conditions are satisfied."
        )
    else:
        failed = [name for name, passed in checks.items() if not passed]
        reasons.append("Critical condition(s) not satisfied: " + ", ".join(failed))

    if student["cgpa"] >= HIGH_CGPA:
        reasons.append("Merit consideration: Yes (CGPA at least 8.50).")
    else:
        reasons.append("Merit consideration: No (CGPA below 8.50).")

    if student["attendance"] >= 90:
        reasons.append("High attendance consideration: Yes (at least 90%).")
    else:
        reasons.append("High attendance consideration: No (below 90%).")

    reasons.append(
        "Extracurricular achievement: "
        + yes_no(student["extracurricular"]) + "."
    )
    reasons.append(
        "Special consideration (first-generation learner or disability): "
        + yes_no(special_consideration) + "."
    )

    result = {
        "status": status,
        "score": score,
        "checks": checks,
        "reasons": reasons,
    }
    student["screening_result"] = result
    return result


def generate_explanation(student):
    """Print detailed explanation for one student's decision."""
    result = calculate_eligibility(student)

    print("\n" + "-" * 68)
    print(f'Student: {student.get("name", "Unknown")} ({student.get("student_id", "")})')
    print(f'Programme: {student.get("programme", "")} | Semester: {student.get("semester", "")}')
    print(f'Status: {result["status"]}')
    print(f'Eligibility Score: {result["score"]}/100')
    print("Explanation:")
    for reason in result["reasons"]:
        print(" -", reason)
    print("-" * 68)


def screen_individual():
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)
    if student is None:
        print("Student ID not found.")
    else:
        generate_explanation(student)


def screen_all_students():
    if not students:
        print("No applications to screen.")
        return
    print("\nSCREENING ALL APPLICATIONS")
    for student in students:
        generate_explanation(student)


def search_student():
    query = input("Enter Student ID or name: ").strip().lower()
    matches = [
        student for student in students
        if query in student["student_id"].lower()
        or query in student["name"].lower()
    ]
    if not matches:
        print("No matching student found.")
    else:
        for student in matches:
            print(
                f'{student["student_id"]} | {student["name"]} | '
                f'{student["programme"]} | CGPA {student["cgpa"]:.2f}'
            )


def display_by_status(target_status):
    found = False
    print(f"\n{target_status.upper()} STUDENTS")
    for student in students:
        result = calculate_eligibility(student)
        if result["status"] == target_status:
            found = True
            print(
                f'{student["student_id"]} | {student["name"]} | '
                f'Score: {result["score"]}'
            )
    if not found:
        print("No students in this classification.")


def rank_eligible_students():
    eligible_statuses = ("Highly Eligible", "Eligible")
    eligible = []

    for student in students:
        result = calculate_eligibility(student)
        if result["status"] in eligible_statuses:
            eligible.append(student)

    # Lambda function is used to rank by score, highest first.
    eligible.sort(
        key=lambda student: student["screening_result"]["score"],
        reverse=True,
    )

    if not eligible:
        print("No fully eligible applicants to rank.")
        return

    print("\nRANKING OF ELIGIBLE APPLICANTS")
    for rank, student in enumerate(eligible, start=1):
        result = student["screening_result"]
        print(
            f'{rank}. {student["name"]} ({student["student_id"]}) - '
            f'{result["status"]}, Score: {result["score"]}'
        )


def display_summary():
    counts = {
        "Highly Eligible": 0,
        "Eligible": 0,
        "Conditionally Eligible": 0,
        "Not Eligible": 0,
        "Invalid Data": 0,
    }

    for student in students:
        result = calculate_eligibility(student)
        counts[result["status"]] = counts.get(result["status"], 0) + 1

    print("\nSCHOLARSHIP SUMMARY")
    print("Total applications:", len(students))
    for status, count in counts.items():
        print(f"{status}: {count}")


def generate_report(student_list):
    """Print a consolidated report with date/time and screening details."""
    now = datetime.now()
    print("\n" + "=" * 88)
    print("CONSOLIDATED SCHOLARSHIP SCREENING REPORT")
    print("Generated on:", now.strftime("%d-%m-%Y %I:%M:%S %p"))
    print("=" * 88)

    print(f'{"Student ID":<14} {"Name":<20} {"Status":<26} {"Score":>7}')
    print("-" * 75)

    # Tuple used for a compact row representation.
    report_rows = []
    for student in student_list:
        result = calculate_eligibility(student)
        report_rows.append((
            student["student_id"],
            student["name"],
            result["status"],
            result["score"],
        ))

    for row in report_rows:
        print(f"{row[0]:<14} {row[1]:<20} {row[2]:<26} {row[3]:>7.2f}")

    print("-" * 75)
    display_summary()


def add_application():
    """Add an application from keyboard input with basic input handling."""
    print("\nADD NEW APPLICATION")
    student_id = input("Student ID: ").strip().upper()
    if not student_id:
        print("Student ID cannot be blank.")
        return
    if find_student(student_id):
        print("This Student ID already exists.")
        return

    name = input("Student Name: ").strip()
    programme = input("Programme: ").strip()

    try:
        semester = int(input("Semester: "))
        cgpa = float(input("CGPA (0-10): "))
        attendance = float(input("Attendance (0-100): "))
        family_income = float(input("Annual family income (₹): "))
        backlogs = int(input("Number of backlogs: "))
    except ValueError:
        print("Invalid number entered. Application was not added.")
        return

    category = input("Category: ").strip() or "Not specified"
    extracurricular = input("Extracurricular achievement? (y/n): ").strip().lower() == "y"
    first_generation = input("First-generation learner? (y/n): ").strip().lower() == "y"
    disability = input("Disability status? (y/n): ").strip().lower() == "y"
    enrollment = input("Enrollment status (Active/Inactive): ").strip().title()

    student = {
        "student_id": student_id,
        "name": name,
        "programme": programme,
        "semester": semester,
        "cgpa": cgpa,
        "attendance": attendance,
        "family_income": family_income,
        "backlogs": backlogs,
        "category": category,
        "extracurricular": extracurricular,
        "first_generation": first_generation,
        "disability": disability,
        "enrollment": enrollment,
    }

    valid, errors = validate_student(student)
    if not valid:
        print("Application has invalid data:")
        for error in errors:
            print(" -", error)
        return

    students.append(student)
    print("Application added successfully.")


def show_date_time():
    print("Current screening date and time:",
          datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))


def main():
    """Run the menu-driven application."""
    menu_options = (
        "1. Display All Applications",
        "2. Screen Individual Student",
        "3. Screen All Students",
        "4. Search Student",
        "5. Display Eligible Students",
        "6. Display Highly Eligible Students",
        "7. Rank Eligible Students",
        "8. Display Scholarship Summary",
        "9. Display Screening Date and Time",
        "10. Generate Consolidated Report",
        "11. Add New Application",
        "12. Exit",
    )

    while True:
        print("\n" + "=" * 55)
        print(" SCHOLARSHIP ELIGIBILITY SCREENING SYSTEM")
        print("=" * 55)
        for option in menu_options:
            print(option)

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_students()
        elif choice == "2":
            screen_individual()
        elif choice == "3":
            screen_all_students()
        elif choice == "4":
            search_student()
        elif choice == "5":
            display_by_status("Eligible")
        elif choice == "6":
            display_by_status("Highly Eligible")
        elif choice == "7":
            rank_eligible_students()
        elif choice == "8":
            display_summary()
        elif choice == "9":
            show_date_time()
        elif choice == "10":
            generate_report(students)
        elif choice == "11":
            add_application()
        elif choice == "12":
            print("Thank you for using the Scholarship Screening System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 12.")


if __name__ == "__main__":
    main()
