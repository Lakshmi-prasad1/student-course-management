import mysql.connector

# Connect to MySQL Database
db = mysql.connector.connect(
    host="localhost",
    user="root",       # change to your MySQL username
    password="password",  # change to your MySQL password
    database="course_management"
)

cursor = db.cursor()

# Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(100),
    credits INT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    course_id INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")

# Functions
def add_student(name, email):
    cursor.execute("INSERT INTO students (name, email) VALUES (%s, %s)", (name, email))
    db.commit()
    print("✅ Student added successfully")

def add_course(course_name, credits):
    cursor.execute("INSERT INTO courses (course_name, credits) VALUES (%s, %s)", (course_name, credits))
    db.commit()
    print("✅ Course added successfully")

def enroll_student(student_id, course_id):
    cursor.execute("INSERT INTO enrollments (student_id, course_id) VALUES (%s, %s)", (student_id, course_id))
    db.commit()
    print("✅ Enrollment successful")

def view_enrollments():
    cursor.execute("""
    SELECT s.name, c.course_name 
    FROM enrollments e
    JOIN students s ON e.student_id = s.student_id
    JOIN courses c ON e.course_id = c.course_id
    """)
    for row in cursor.fetchall():
        print(f"Student: {row[0]} → Course: {row[1]}")

# Demo
if __name__ == "__main__":
    while True:
        print("\n--- Student Course Management ---")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. View Enrollments")
        print("5. Exit")
        
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            email = input("Enter student email: ")
            add_student(name, email)

        elif choice == "2":
            course_name = input("Enter course name: ")
            credits = int(input("Enter course credits: "))
            add_course(course_name, credits)

        elif choice == "3":
            student_id = int(input("Enter student ID: "))
            course_id = int(input("Enter course ID: "))
            enroll_student(student_id, course_id)

        elif choice == "4":
            view_enrollments()

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("❌ Invalid choice, try again.")
