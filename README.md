# University Management System (Python & MySQL)

A command-line interface (CLI) application built with Python and MySQL to manage student records, academic courses, enrollments, and automated GPA calculations.

## Features
- **Student Management:** Register and store student profiles (Name, Email, Major).
- **Course Management:** Add academic courses with assigned credit hours.
- **Enrollment & Grading:** Link students to courses and record grades out of 100.
- **Automated GPA Report:** Dynamically joins relational tables (`students`, `courses`, `enrollments`) to calculate and display weighted GPAs on a 4.00 scale.

## Tech Stack
- **Language:** Python 3 (OOP Architecture)
- **Database:** MySQL
- **Connector:** `mysql-connector-python`

## Setup & Installation
1. Run the SQL script in `schema.sql` using MySQL Workbench to create the `university_db` schema and tables.
2. Install the required dependency:
   ```bash
   pip install mysql-connector-python