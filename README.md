# Scholarship Eligibility Screening System

A menu-driven Python application that screens university scholarship applications using predefined, rule-based conditions. The system validates student records, checks mandatory eligibility requirements, classifies applicants, calculates a screening score, ranks eligible applicants, explains decisions, and displays a consolidated report with the screening date and time.

> **Academic project note:** This project uses a hypothetical Merit-Cum-Means Scholarship and illustrative sample student records. Its rules and score are for academic demonstration; they are not an official scholarship policy or a final award decision.

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Eligibility Rules](#eligibility-rules)
- [Eligibility Classification](#eligibility-classification)
- [Screening Score](#screening-score)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Application Menu](#application-menu)
- [Sample Student Records](#sample-student-records)
- [Python Concepts Demonstrated](#python-concepts-demonstrated)
- [Limitations](#limitations)
- [Possible Future Improvements](#possible-future-improvements)

## Project Overview

Universities may receive many scholarship applications, and checking every application manually can take time. This project demonstrates how Python can apply the same eligibility rules to each application and provide a clear explanation of the result.

Student applications are stored in a **list of dictionaries** in a separate data module. The main program imports those records and evaluates each student through individual functions. The system is deterministic: the same input data and rules produce the same eligibility result.

## Features

- Stores multiple student applications using a list of dictionaries.
- Keeps student data separate from the main application code.
- Validates student IDs, names, CGPA, attendance, income, backlogs, semester, and enrollment status.
- Checks academic, attendance, financial, backlog, and enrollment requirements separately.
- Classifies each applicant into one of four eligibility categories, with an additional `Invalid Data` result for invalid records.
- Calculates a transparent score out of 100 for ranking purposes.
- Provides a written explanation of passed and failed conditions.
- Searches for a student by ID or name.
- Displays all applications, eligible students, and highly eligible students.
- Ranks fully eligible applicants by score in descending order.
- Displays a screening summary and the current date and time.
- Accepts a new student application during the running session.
- Uses only Python's standard library; no third-party packages or database are required.

## Eligibility Rules

The following mandatory conditions are implemented in the program:

| Mandatory condition | Rule |
|---|---:|
| Minimum CGPA | 7.00 |
| Minimum attendance | 75% |
| Maximum annual family income | ₹5,00,000 |
| Maximum academic backlogs | 1 |
| Enrollment status | Active |

A student satisfies the normal mandatory requirements only when **all five conditions** are true.

The program also checks the following additional considerations separately:

- **Merit condition:** CGPA is at least 8.50.
- **High attendance consideration:** attendance is at least 90% in the explanation.
- **Extracurricular achievement:** whether the student has an extracurricular achievement.
- **Special consideration:** whether the student is a first-generation learner or has a disability.

These additional considerations are shown in the student's explanation. The current score formula awards points for extracurricular achievement, but does not add score points for first-generation learner or disability status.

## Eligibility Classification

| Classification | Implemented condition |
|---|---|
| **Highly Eligible** | All mandatory conditions are satisfied, CGPA is at least 8.50, and attendance is at least 85%. |
| **Eligible** | All mandatory conditions are satisfied, but both highly eligible thresholds are not met. |
| **Conditionally Eligible** | CGPA is at least 6.75 but below 7.00, and the other mandatory conditions (attendance, income, backlogs, and active enrollment) are satisfied. |
| **Not Eligible** | One or more critical conditions are not satisfied, except for the defined conditional CGPA range. |

Invalid information is reported separately as **Invalid Data**. It is not counted as one of the four scholarship categories.

## Screening Score

The application calculates a score out of 100 to support ranking. The formula used in `code/main.py` is:

| Score component | Maximum points |
|---|---:|
| Academic performance | 40 |
| Attendance | 25 |
| Financial condition | 20 |
| Backlog record | 10 |
| Extracurricular achievement | 5 |
| **Total** | **100** |

Calculation details:

- Academic points are calculated from CGPA on a 10-point scale.
- Attendance points are calculated from the attendance percentage.
- Financial points are 20 when annual family income is within ₹5,00,000. Above that limit, points decrease by 1 for each additional ₹50,000, down to a minimum of 0.
- Backlog points start at 10 and decrease by 5 for each backlog, down to a minimum of 0.
- Extracurricular achievement adds 5 points when the value is `True`.

**Important:** The score is used for project-level comparison and ranking. It does not override the mandatory eligibility rules. Only applicants classified as `Highly Eligible` or `Eligible` are included in the ranking list.

## Project Structure

The repository keeps the code and student data in separate folders:

```text
Scholarship_Eligibility_Screening_System/
│
├── README.md
│
├── code/
│   └── main.py
│
└── data/
    ├── __init__.py
    └── students.py
```

- `code/main.py` — contains the menu, validation functions, eligibility checks, score calculation, ranking, explanations, and report display.
- `data/students.py` — contains the sample student application records in a list of dictionaries.
- `data/__init__.py` — marks `data` as a Python package so the main program can import the student records.

**Keep the `code` and `data` folders side by side** inside the same project root. Do not rename the `data` folder or `students.py` unless you also update the import in `main.py`.

## Requirements

- Python 3.8 or later
- VS Code, Python IDLE, or another Python editor/terminal
- No external Python packages

## How to Run

1. Download or clone this repository.
2. Extract the project if it was downloaded as a ZIP file.
3. Open the `Scholarship_Eligibility_Screening_System` project root in VS Code.
4. Open the integrated terminal in that root folder.
5. Run:

   ```bash
   python code/main.py
   ```

On some systems, use `python3` instead:

```bash
python3 code/main.py
```

The program should display the **Scholarship Eligibility Screening System** menu in the terminal.

## Application Menu

The program provides the following options:

1. Display All Applications
2. Screen Individual Student
3. Screen All Students
4. Search Student
5. Display Eligible Students
6. Display Highly Eligible Students
7. Rank Eligible Students
8. Display Scholarship Summary
9. Display Screening Date and Time
10. Generate Consolidated Report
11. Add New Application
12. Exit

Use the number shown beside an option when the program asks for your choice.

## Sample Student Records

The repository includes four illustrative sample applications in `data/students.py`:

| Student ID | Student name | Programme | CGPA | Attendance | Expected classification |
|---|---|---|---:|---:|---|
| AUBC24001 | Rahul Sen | B.Com | 8.24 | 82% | Eligible |
| AUBC24002 | Priya Das | BCA | 9.10 | 92% | Highly Eligible |
| AUBC24003 | Aman Roy | BCA | 6.85 | 80% | Conditionally Eligible |
| AUBC24004 | Neha Paul | BBA | 7.30 | 78% | Not Eligible |

These are sample records for demonstration. They can be edited in `data/students.py`. Ensure the values follow the data format expected by the program.

## Python Concepts Demonstrated

This project demonstrates introductory Python concepts, including:

- Variables, constants, and data types
- Arithmetic, comparison, and logical operators
- `if`, `elif`, and `else` conditional statements
- `for` and `while` loops
- Lists, tuples, and dictionaries
- String methods such as `strip()`, `lower()`, `upper()`, and `title()`
- User-defined functions, arguments, and return values
- Lambda functions for sorting applicants
- The `datetime` module for displaying screening date and time
- Basic input validation and exception handling
- Importing data from a separate Python module

## Limitations

- The application is command-line based and does not have a graphical user interface.
- Student records are stored in Python source code rather than a database or persistent storage file.
- New applications added through the menu remain in memory only for the current program session; they are not saved after the program closes.
- The consolidated report is displayed in the terminal; the current implementation does not save it as a `.txt`, PDF, or Excel file.
- The eligibility rules and score are illustrative and should not be treated as official university scholarship policy.

## Possible Future Improvements

- Save and load student records using CSV or JSON files.
- Add permanent data storage using a database.
- Develop a graphical user interface.
- Export screening reports to PDF or Excel.
- Add charts and visual summaries of application results.
- Support separate rule sets for different scholarship schemes.

---

## Author

**Aritram Saha**  
Student Code: `BWU/BCA/25/049`  
Department: Computational Sciences  
Institution: Brainware University

**Academic Year:** 2026–27

---

This project was developed for academic learning and demonstration of Python programming concepts.
