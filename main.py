import mysql.connector

class UniversitySystem:
    def __init__(self, host, user, password, database):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor()

    def add_student(self, name, email, major):
        query = "INSERT INTO students (full_name, email, major) VALUES (%s, %s, %s)"
        self.cursor.execute(query, (name, email, major))
        self.conn.commit()
        print(f"Student '{name}' added successfully!")

    def add_course(self, course_name, credits):
        query = "INSERT INTO courses (course_name, credit_hours) VALUES (%s, %s)"
        self.cursor.execute(query, (course_name, credits))
        self.conn.commit()
        print(f"Course '{course_name}' added successfully!")

    def enroll_student(self, student_id, course_id, grade):
        query = "INSERT INTO enrollments (student_id, course_id, grade) VALUES (%s, %s, %s)"
        self.cursor.execute(query, (student_id, course_id, grade))
        self.conn.commit()
        print("Enrollment recorded successfully!")

    def get_student_report(self, student_id):
        query = """
        SELECT s.full_name, c.course_name, c.credit_hours, e.grade
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
        WHERE s.student_id = %s
        """
        self.cursor.execute(query, (student_id,))
        records = self.cursor.fetchall()
        
        if not records:
            print("No records found for this student.")
            return

        print(f"\n--- Academic Report for {records[0][0]} ---")
        total_points = 0
        total_credits = 0
        for row in records:
            _, course, credits, grade = row
            print(f"Course: {course} | Credits: {credits} | Grade: {grade}")
            total_points += (float(grade) / 25.0) * credits  # تحويل الدرجة لمعدل من 4
            total_credits += credits
        
        gpa = total_points / total_credits if total_credits > 0 else 0
        print(f"Calculated GPA: {gpa:.2f} / 4.00\n")

    def close(self):
        self.cursor.close()
        self.conn.close()

if __name__ == "__main__":
    db = UniversitySystem("localhost", "python_user", "123456", "university_db")
    
    while True:
        print("\n1. Add Student\n2. Add Course\n3. Enroll & Grade Student\n4. View Student GPA Report\n5. Exit")
        choice = input("Choose an option: ")
        
        if choice == '1':
            name = input("Full Name: ")
            email = input("Email: ")
            major = input("Major (e.g., CS, AI): ")
            db.add_student(name, email, major)
        elif choice == '2':
            cname = input("Course Name: ")
            credits = int(input("Credit Hours: "))
            db.add_course(cname, credits)
        elif choice == '3':
            sid = int(input("Student ID: "))
            cid = int(input("Course ID: "))
            grade = float(input("Grade (out of 100): "))
            db.enroll_student(sid, cid, grade)
        elif choice == '4':
            sid = int(input("Student ID: "))
            db.get_student_report(sid)
        elif choice == '5':
            db.close()
            break