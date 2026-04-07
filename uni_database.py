import sqlite3
from datetime import datetime
import hashlib


class UniversityDB:
    def __init__(self):
        self.conn = sqlite3.connect('university_system.db')
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # Students table (with login credentials)
        self.cursor.execute('''
                            CREATE TABLE IF NOT EXISTS students
                            (
                                id
                                INTEGER
                                PRIMARY
                                KEY
                                AUTOINCREMENT,
                                student_id
                                TEXT
                                UNIQUE
                                NOT
                                NULL,
                                name
                                TEXT
                                NOT
                                NULL,
                                department
                                TEXT
                                NOT
                                NULL,
                                batch
                                TEXT
                                NOT
                                NULL,
                                email
                                TEXT,
                                phone
                                TEXT,
                                password
                                TEXT
                                NOT
                                NULL,
                                created_date
                                TEXT
                            )
                            ''')

        # Courses table
        self.cursor.execute('''
                            CREATE TABLE IF NOT EXISTS courses
                            (
                                id
                                INTEGER
                                PRIMARY
                                KEY
                                AUTOINCREMENT,
                                student_id
                                TEXT
                                NOT
                                NULL,
                                semester
                                INTEGER
                                NOT
                                NULL,
                                course_code
                                TEXT
                                NOT
                                NULL,
                                course_name
                                TEXT
                                NOT
                                NULL,
                                credit_hours
                                REAL
                                NOT
                                NULL,
                                FOREIGN
                                KEY
                            (
                                student_id
                            ) REFERENCES students
                            (
                                student_id
                            )
                                )
                            ''')

        # Results table
        self.cursor.execute('''
                            CREATE TABLE IF NOT EXISTS results
                            (
                                id
                                INTEGER
                                PRIMARY
                                KEY
                                AUTOINCREMENT,
                                student_id
                                TEXT
                                NOT
                                NULL,
                                semester
                                INTEGER
                                NOT
                                NULL,
                                course_code
                                TEXT
                                NOT
                                NULL,
                                marks_obtained
                                REAL
                                NOT
                                NULL,
                                grade
                                TEXT
                                NOT
                                NULL,
                                grade_point
                                REAL
                                NOT
                                NULL,
                                FOREIGN
                                KEY
                            (
                                student_id
                            ) REFERENCES students
                            (
                                student_id
                            )
                                )
                            ''')

        # GPA History
        self.cursor.execute('''
                            CREATE TABLE IF NOT EXISTS gpa_history
                            (
                                id
                                INTEGER
                                PRIMARY
                                KEY
                                AUTOINCREMENT,
                                student_id
                                TEXT
                                NOT
                                NULL,
                                semester
                                INTEGER
                                NOT
                                NULL,
                                sgpa
                                REAL
                                NOT
                                NULL,
                                cgpa
                                REAL
                                NOT
                                NULL,
                                total_credits
                                REAL
                                NOT
                                NULL,
                                earned_credits
                                REAL
                                NOT
                                NULL
                            )
                            ''')

        self.conn.commit()

    # Hash password
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    # Student Registration
    def register_student(self, student_id, name, department, batch, email, phone, password):
        try:
            hashed_password = self.hash_password(password)
            self.cursor.execute('''
                                INSERT INTO students (student_id, name, department, batch, email, phone, password,
                                                      created_date)
                                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                                ''', (student_id, name, department, batch, email, phone, hashed_password,
                                      datetime.now().strftime("%Y-%m-%d")))
            self.conn.commit()
            return True, "Registration successful! Please login."
        except sqlite3.IntegrityError:
            return False, "Student ID already exists! Please login."

    # Student Login
    def login_student(self, student_id, password):
        hashed_password = self.hash_password(password)
        self.cursor.execute('''
                            SELECT *
                            FROM students
                            WHERE student_id = ?
                              AND password = ?
                            ''', (student_id, hashed_password))
        student = self.cursor.fetchone()

        if student:
            return True, student
        else:
            return False, "Invalid Student ID or Password!"

    # Get student by ID
    def get_student(self, student_id):
        self.cursor.execute('SELECT * FROM students WHERE student_id = ?', (student_id,))
        return self.cursor.fetchone()

    def get_all_students(self):
        self.cursor.execute('SELECT student_id, name, department, batch, email FROM students ORDER BY student_id')
        return self.cursor.fetchall()

    # Course Operations
    def add_course(self, student_id, semester, course_code, course_name, credit_hours):
        self.cursor.execute('''
                            SELECT *
                            FROM courses
                            WHERE student_id = ?
                              AND semester = ?
                              AND course_code = ?
                            ''', (student_id, semester, course_code))

        if self.cursor.fetchone():
            return False, "Course already exists!"

        self.cursor.execute('''
                            INSERT INTO courses (student_id, semester, course_code, course_name, credit_hours)
                            VALUES (?, ?, ?, ?, ?)
                            ''', (student_id, semester, course_code, course_name, credit_hours))
        self.conn.commit()
        return True, "Course added!"

    def get_courses_by_semester(self, student_id, semester):
        self.cursor.execute('''
                            SELECT *
                            FROM courses
                            WHERE student_id = ?
                              AND semester = ?
                            ORDER BY course_code
                            ''', (student_id, semester))
        return self.cursor.fetchall()

    def get_all_courses(self, student_id):
        self.cursor.execute('''
                            SELECT *
                            FROM courses
                            WHERE student_id = ?
                            ORDER BY semester, course_code
                            ''', (student_id,))
        return self.cursor.fetchall()

    def delete_course(self, course_id):
        self.cursor.execute('DELETE FROM courses WHERE id = ?', (course_id,))
        self.conn.commit()

    # Result Operations
    def save_result(self, student_id, semester, course_code, marks, grade, grade_point):
        self.cursor.execute('''
            INSERT OR REPLACE INTO results (student_id, semester, course_code, marks_obtained, grade, grade_point)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (student_id, semester, course_code, marks, grade, grade_point))
        self.conn.commit()

    def get_results_by_semester(self, student_id, semester):
        self.cursor.execute('''
                            SELECT r.*, c.course_name, c.credit_hours
                            FROM results r
                                     JOIN courses c ON r.course_code = c.course_code
                                AND r.student_id = c.student_id AND r.semester = c.semester
                            WHERE r.student_id = ?
                              AND r.semester = ?
                            ORDER BY r.course_code
                            ''', (student_id, semester))
        return self.cursor.fetchall()

    def get_all_results(self, student_id):
        self.cursor.execute('''
                            SELECT r.semester,
                                   r.course_code,
                                   c.course_name,
                                   c.credit_hours,
                                   r.marks_obtained,
                                   r.grade,
                                   r.grade_point
                            FROM results r
                                     JOIN courses c ON r.course_code = c.course_code
                                AND r.student_id = c.student_id AND r.semester = c.semester
                            WHERE r.student_id = ?
                            ORDER BY r.semester, r.course_code
                            ''', (student_id,))
        return self.cursor.fetchall()

    # GPA Calculation
    def calculate_sgpa_cgpa(self, student_id, semester):
        self.cursor.execute('''
                            SELECT r.grade_point, c.credit_hours
                            FROM results r
                                     JOIN courses c ON r.course_code = c.course_code
                                AND r.student_id = c.student_id AND r.semester = c.semester
                            WHERE r.student_id = ?
                              AND r.semester = ?
                            ''', (student_id, semester))

        semester_results = self.cursor.fetchall()

        total_points = 0
        total_credits = 0

        for grade_point, credit_hours in semester_results:
            total_points += grade_point * credit_hours
            total_credits += credit_hours

        sgpa = total_points / total_credits if total_credits > 0 else 0

        self.cursor.execute('''
                            SELECT SUM(r.grade_point * c.credit_hours), SUM(c.credit_hours)
                            FROM results r
                                     JOIN courses c ON r.course_code = c.course_code
                                AND r.student_id = c.student_id AND r.semester = c.semester
                            WHERE r.student_id = ?
                              AND r.semester <= ?
                            ''', (student_id, semester))

        all_results = self.cursor.fetchone()
        total_all_points = all_results[0] or 0
        total_all_credits = all_results[1] or 0

        cgpa = total_all_points / total_all_credits if total_all_credits > 0 else 0

        self.cursor.execute('''
            INSERT OR REPLACE INTO gpa_history (student_id, semester, sgpa, cgpa, total_credits, earned_credits)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (student_id, semester, round(sgpa, 2), round(cgpa, 2), total_credits, total_credits))

        self.conn.commit()

        return round(sgpa, 2), round(cgpa, 2)

    def get_gpa_history(self, student_id):
        self.cursor.execute('''
                            SELECT semester, sgpa, cgpa
                            FROM gpa_history
                            WHERE student_id = ?
                            ORDER BY semester
                            ''', (student_id,))
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()