import customtkinter as ctk
from tkinter import messagebox, ttk
from uni_database import UniversityDB
from uni_calculator import UniversityCalculator

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class LoginApp:
    def __init__(self):
        self.db = UniversityDB()
        self.app = ctk.CTk()
        self.app.title("University Result Management System")
        self.app.geometry("1300x750")

        self.current_student_id = None
        self.current_student_name = None
        self.current_student_data = None

        self.show_welcome_page()

    def clear_window(self):
        for widget in self.app.winfo_children():
            widget.destroy()

    def show_welcome_page(self):
        self.clear_window()

        # Welcome Frame
        welcome_frame = ctk.CTkFrame(self.app, corner_radius=20)
        welcome_frame.pack(expand=True, fill="both", padx=50, pady=50)

        # Logo/Title
        ctk.CTkLabel(welcome_frame, text="🎓", font=("Arial", 80)).pack(pady=20)
        ctk.CTkLabel(welcome_frame, text="UNIVERSITY RESULT MANAGEMENT SYSTEM",
                     font=("Arial", 32, "bold"), text_color="#00FF00").pack(pady=10)
        ctk.CTkLabel(welcome_frame, text="1st - 8th Semester | CGPA Calculator",
                     font=("Arial", 18), text_color="#AAAAAA").pack(pady=5)

        ctk.CTkLabel(welcome_frame, text="=" * 60, font=("Arial", 14)).pack(pady=20)

        # Buttons
        button_frame = ctk.CTkFrame(welcome_frame, fg_color="transparent")
        button_frame.pack(pady=30)

        login_btn = ctk.CTkButton(button_frame, text="🔐 LOGIN", command=self.show_login_page,
                                  font=("Arial", 18, "bold"), width=250, height=60, fg_color="#2196F3")
        login_btn.pack(side="left", padx=20)

        register_btn = ctk.CTkButton(button_frame, text="📝 REGISTER", command=self.show_register_page,
                                     font=("Arial", 18, "bold"), width=250, height=60, fg_color="#00AA00")
        register_btn.pack(side="left", padx=20)

        # Footer
        ctk.CTkLabel(welcome_frame, text="© 2024 University Result Management System",
                     font=("Arial", 12), text_color="#666666").pack(side="bottom", pady=20)

    def show_register_page(self):
        self.clear_window()

        register_frame = ctk.CTkFrame(self.app, corner_radius=20)
        register_frame.pack(expand=True, fill="both", padx=50, pady=30)

        ctk.CTkLabel(register_frame, text="📝 STUDENT REGISTRATION",
                     font=("Arial", 28, "bold"), text_color="#00FF00").pack(pady=20)

        form_frame = ctk.CTkFrame(register_frame)
        form_frame.pack(pady=20)

        fields = [
            ("Student ID (e.g., CSE-2024-001):", "student_id"),
            ("Full Name:", "name"),
            ("Department (CSE/EEE/BBA):", "dept"),
            ("Batch (2020-2024):", "batch"),
            ("Email Address:", "email"),
            ("Phone Number:", "phone"),
            ("Password:", "password"),
            ("Confirm Password:", "confirm_password")
        ]

        self.reg_entries = {}

        for i, (label, key) in enumerate(fields):
            ctk.CTkLabel(form_frame, text=label, font=("Arial", 14)).grid(row=i, column=0, pady=10, padx=10, sticky="e")
            entry = ctk.CTkEntry(form_frame, width=300, font=("Arial", 14), show="*" if "password" in key else "")
            entry.grid(row=i, column=1, pady=10, padx=10)
            self.reg_entries[key] = entry

        def do_register():
            student_id = self.reg_entries['student_id'].get().strip()
            name = self.reg_entries['name'].get().strip()
            dept = self.reg_entries['dept'].get().strip()
            batch = self.reg_entries['batch'].get().strip()
            email = self.reg_entries['email'].get().strip()
            phone = self.reg_entries['phone'].get().strip()
            password = self.reg_entries['password'].get()
            confirm = self.reg_entries['confirm_password'].get()

            if not all([student_id, name, dept, batch, email, phone, password]):
                messagebox.showerror("Error", "Please fill all fields!")
                return

            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match!")
                return

            if len(password) < 4:
                messagebox.showerror("Error", "Password must be at least 4 characters!")
                return

            success, msg = self.db.register_student(student_id, name, dept, batch, email, phone, password)

            if success:
                messagebox.showinfo("Success", msg)
                self.show_login_page()
            else:
                messagebox.showerror("Error", msg)

        btn_frame = ctk.CTkFrame(register_frame, fg_color="transparent")
        btn_frame.pack(pady=20)

        register_btn = ctk.CTkButton(btn_frame, text="REGISTER", command=do_register,
                                     font=("Arial", 16, "bold"), height=45, width=200, fg_color="#00AA00")
        register_btn.pack(side="left", padx=10)

        back_btn = ctk.CTkButton(btn_frame, text="BACK TO WELCOME", command=self.show_welcome_page,
                                 font=("Arial", 16, "bold"), height=45, width=200, fg_color="#FF4444")
        back_btn.pack(side="left", padx=10)

    def show_login_page(self):
        self.clear_window()

        login_frame = ctk.CTkFrame(self.app, corner_radius=20)
        login_frame.pack(expand=True, fill="both", padx=100, pady=100)

        ctk.CTkLabel(login_frame, text="🔐 STUDENT LOGIN",
                     font=("Arial", 28, "bold"), text_color="#00FF00").pack(pady=30)

        form_frame = ctk.CTkFrame(login_frame)
        form_frame.pack(pady=30)

        ctk.CTkLabel(form_frame, text="Student ID:", font=("Arial", 14)).grid(row=0, column=0, pady=10, padx=10,
                                                                              sticky="e")
        self.login_id = ctk.CTkEntry(form_frame, width=300, font=("Arial", 14))
        self.login_id.grid(row=0, column=1, pady=10, padx=10)

        ctk.CTkLabel(form_frame, text="Password:", font=("Arial", 14)).grid(row=1, column=0, pady=10, padx=10,
                                                                            sticky="e")
        self.login_password = ctk.CTkEntry(form_frame, width=300, font=("Arial", 14), show="*")
        self.login_password.grid(row=1, column=1, pady=10, padx=10)

        def do_login():
            student_id = self.login_id.get().strip()
            password = self.login_password.get()

            if not student_id or not password:
                messagebox.showerror("Error", "Please enter Student ID and Password!")
                return

            success, result = self.db.login_student(student_id, password)

            if success:
                self.current_student_id = result[1]
                self.current_student_name = result[2]
                self.current_student_data = result
                messagebox.showinfo("Welcome", f"Welcome back, {result[2]}!")
                self.show_dashboard()
            else:
                messagebox.showerror("Error", result)

        btn_frame = ctk.CTkFrame(login_frame, fg_color="transparent")
        btn_frame.pack(pady=20)

        login_btn = ctk.CTkButton(btn_frame, text="LOGIN", command=do_login,
                                  font=("Arial", 16, "bold"), height=45, width=200, fg_color="#2196F3")
        login_btn.pack(side="left", padx=10)

        back_btn = ctk.CTkButton(btn_frame, text="BACK TO WELCOME", command=self.show_welcome_page,
                                 font=("Arial", 16, "bold"), height=45, width=200, fg_color="#FF4444")
        back_btn.pack(side="left", padx=10)

        # Enter key bind
        self.login_password.bind('<Return>', lambda event: do_login())

    def show_dashboard(self):
        self.clear_window()

        # Header
        header_frame = ctk.CTkFrame(self.app, height=80, corner_radius=0)
        header_frame.pack(fill="x")

        ctk.CTkLabel(header_frame, text="🎓 UNIVERSITY RESULT MANAGEMENT SYSTEM",
                     font=("Arial", 24, "bold"), text_color="#00FF00").pack(pady=15)

        # Student Info Bar
        info_bar = ctk.CTkFrame(self.app, height=50, fg_color="#1a1a2e")
        info_bar.pack(fill="x", padx=20, pady=5)

        ctk.CTkLabel(info_bar,
                     text=f"Welcome, {self.current_student_name} | ID: {self.current_student_id} | Dept: {self.current_student_data[3]} | Batch: {self.current_student_data[4]}",
                     font=("Arial", 14), text_color="#00FF00").pack(pady=10)

        # Main Content with Sidebar
        main_frame = ctk.CTkFrame(self.app)
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Sidebar
        sidebar = ctk.CTkFrame(main_frame, width=280, corner_radius=10)
        sidebar.pack(side="left", fill="y", padx=10, pady=10)
        sidebar.pack_propagate(False)
        sidebar.configure(width=280)

        # Profile Section
        profile_frame = ctk.CTkFrame(sidebar, corner_radius=10)
        profile_frame.pack(fill="x", pady=10, padx=10)

        ctk.CTkLabel(profile_frame, text="👨‍🎓", font=("Arial", 40)).pack(pady=5)
        ctk.CTkLabel(profile_frame, text=self.current_student_name, font=("Arial", 16, "bold")).pack()
        ctk.CTkLabel(profile_frame, text=self.current_student_id, font=("Arial", 12), text_color="#AAAAAA").pack()

        ctk.CTkLabel(sidebar, text="=" * 30, font=("Arial", 10)).pack(pady=10)

        # Menu Buttons
        menu_items = [
            ("📚 My Subjects", self.show_subjects_tab),
            ("📝 Enter Marks", self.show_marks_tab),
            ("📊 View Result", self.show_result_tab),
            ("📈 Transcript", self.show_transcript_tab),
            ("🚪 Logout", self.show_welcome_page)
        ]

        for text, command in menu_items:
            btn = ctk.CTkButton(sidebar, text=text, command=command,
                                font=("Arial", 14), height=45, corner_radius=8)
            btn.pack(pady=8, padx=10, fill="x")

        # Content Area
        self.content_frame = ctk.CTkFrame(main_frame, corner_radius=10)
        self.content_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # Show default content
        self.show_dashboard_content()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_dashboard_content(self):
        self.clear_content()

        ctk.CTkLabel(self.content_frame, text="🏠 DASHBOARD",
                     font=("Arial", 24, "bold"), text_color="#00FF00").pack(pady=20)

        # Statistics Cards
        stats_frame = ctk.CTkFrame(self.content_frame)
        stats_frame.pack(fill="x", pady=20, padx=20)

        courses = self.db.get_all_courses(self.current_student_id)
        results = self.db.get_all_results(self.current_student_id)
        gpa_history = self.db.get_gpa_history(self.current_student_id)

        # Card 1: Total Subjects
        card1 = ctk.CTkFrame(stats_frame, corner_radius=10, fg_color="#1a1a2e")
        card1.pack(side="left", expand=True, fill="both", padx=10, pady=10)
        ctk.CTkLabel(card1, text="📚 Total Subjects", font=("Arial", 14)).pack(pady=10)
        ctk.CTkLabel(card1, text=str(len(courses)), font=("Arial", 32, "bold"), text_color="#00FF00").pack(pady=10)

        # Card 2: Completed Semesters
        completed_sems = len(set([r[0] for r in results])) if results else 0
        card2 = ctk.CTkFrame(stats_frame, corner_radius=10, fg_color="#1a1a2e")
        card2.pack(side="left", expand=True, fill="both", padx=10, pady=10)
        ctk.CTkLabel(card2, text="📖 Semesters Done", font=("Arial", 14)).pack(pady=10)
        ctk.CTkLabel(card2, text=str(completed_sems), font=("Arial", 32, "bold"), text_color="#00FF00").pack(pady=10)

        # Card 3: Current CGPA
        final_cgpa = gpa_history[-1][2] if gpa_history else 0
        card3 = ctk.CTkFrame(stats_frame, corner_radius=10, fg_color="#1a1a2e")
        card3.pack(side="left", expand=True, fill="both", padx=10, pady=10)
        ctk.CTkLabel(card3, text="📊 Current CGPA", font=("Arial", 14)).pack(pady=10)
        ctk.CTkLabel(card3, text=str(final_cgpa), font=("Arial", 32, "bold"), text_color="#00FF00").pack(pady=10)

        # Quick Guide
        guide_frame = ctk.CTkFrame(self.content_frame, corner_radius=10)
        guide_frame.pack(fill="x", pady=20, padx=20)

        ctk.CTkLabel(guide_frame, text="📌 Quick Guide", font=("Arial", 18, "bold")).pack(pady=10)

        guide_text = """
        1. First, go to 'My Subjects' and add all your subjects for each semester
        2. Then go to 'Enter Marks' to input your marks for each subject
        3. View your result semester-wise in 'View Result'
        4. Generate your full 8-semester transcript in 'Transcript'
        """

        ctk.CTkLabel(guide_frame, text=guide_text, font=("Arial", 13), justify="left").pack(pady=10)

    def show_subjects_tab(self):
        self.clear_content()

        ctk.CTkLabel(self.content_frame, text="📚 MY SUBJECTS",
                     font=("Arial", 24, "bold"), text_color="#00FF00").pack(pady=20)

        # Semester Selection
        sem_frame = ctk.CTkFrame(self.content_frame)
        sem_frame.pack(pady=20)

        ctk.CTkLabel(sem_frame, text="Select Semester:", font=("Arial", 14)).pack(side="left", padx=10)
        self.subject_semester = ctk.CTkComboBox(sem_frame, values=["1", "2", "3", "4", "5", "6", "7", "8"], width=100)
        self.subject_semester.pack(side="left", padx=10)

        self.subject_form_frame = ctk.CTkFrame(self.content_frame)

        def load_semester():
            semester = self.subject_semester.get()

            for widget in self.subject_form_frame.winfo_children():
                widget.destroy()

            self.subject_form_frame.pack(fill="both", expand=True, pady=20, padx=50)

            ctk.CTkLabel(self.subject_form_frame, text=f"Semester {semester} Subjects",
                         font=("Arial", 16, "bold"), text_color="#00AAFF").pack(pady=10)

            # Add Subject Form
            entry_frame = ctk.CTkFrame(self.subject_form_frame)
            entry_frame.pack(pady=10)

            ctk.CTkLabel(entry_frame, text="Course Code:", font=("Arial", 13)).grid(row=0, column=0, padx=5, pady=5)
            code_entry = ctk.CTkEntry(entry_frame, width=150)
            code_entry.grid(row=0, column=1, padx=5, pady=5)

            ctk.CTkLabel(entry_frame, text="Course Name:", font=("Arial", 13)).grid(row=0, column=2, padx=5, pady=5)
            name_entry = ctk.CTkEntry(entry_frame, width=200)
            name_entry.grid(row=0, column=3, padx=5, pady=5)

            ctk.CTkLabel(entry_frame, text="Credit Hours:", font=("Arial", 13)).grid(row=0, column=4, padx=5, pady=5)
            credit_entry = ctk.CTkEntry(entry_frame, width=80)
            credit_entry.grid(row=0, column=5, padx=5, pady=5)

            def add_course():
                code = code_entry.get().strip().upper()
                name = name_entry.get().strip()
                credit = credit_entry.get().strip()

                if not all([code, name, credit]):
                    messagebox.showerror("Error", "Please fill all fields!")
                    return

                try:
                    credit_float = float(credit)
                    if credit_float <= 0:
                        raise ValueError
                except ValueError:
                    messagebox.showerror("Error", "Invalid credit hours!")
                    return

                success, msg = self.db.add_course(self.current_student_id, int(semester), code, name, credit_float)
                if success:
                    messagebox.showinfo("Success", f"Course {code} added!")
                    code_entry.delete(0, 'end')
                    name_entry.delete(0, 'end')
                    credit_entry.delete(0, 'end')
                    refresh_course_list()
                else:
                    messagebox.showerror("Error", msg)

            add_btn = ctk.CTkButton(entry_frame, text="+ Add Subject", command=add_course, fg_color="#00AA00")
            add_btn.grid(row=0, column=6, padx=10, pady=5)

            # Course List
            course_tree_frame = ctk.CTkFrame(self.subject_form_frame)
            course_tree_frame.pack(fill="both", expand=True, pady=10)

            columns = ("ID", "Code", "Course Name", "Credits")
            course_tree = ttk.Treeview(course_tree_frame, columns=columns, show="headings", height=8)

            for col in columns:
                course_tree.heading(col, text=col)
                course_tree.column(col, width=150 if col != "Course Name" else 300)

            def refresh_course_list():
                for item in course_tree.get_children():
                    course_tree.delete(item)

                courses = self.db.get_courses_by_semester(self.current_student_id, int(semester))
                for course in courses:
                    course_tree.insert("", "end", values=(course[0], course[3], course[4], course[5]))

            def delete_selected():
                selected = course_tree.selection()
                if selected:
                    course_id = course_tree.item(selected[0])['values'][0]
                    self.db.delete_course(course_id)
                    refresh_course_list()
                    messagebox.showinfo("Success", "Course deleted!")

            refresh_course_list()
            course_tree.pack(fill="both", expand=True)

            delete_btn = ctk.CTkButton(self.subject_form_frame, text="Delete Selected Subject",
                                       command=delete_selected, fg_color="#FF4444")
            delete_btn.pack(pady=5)

        load_btn = ctk.CTkButton(sem_frame, text="Load Semester", command=load_semester, fg_color="#2196F3")
        load_btn.pack(side="left", padx=20)

    def show_marks_tab(self):
        self.clear_content()

        ctk.CTkLabel(self.content_frame, text="📝 ENTER MARKS",
                     font=("Arial", 24, "bold"), text_color="#00FF00").pack(pady=20)

        sem_frame = ctk.CTkFrame(self.content_frame)
        sem_frame.pack(pady=20)

        ctk.CTkLabel(sem_frame, text="Select Semester:", font=("Arial", 14)).pack(side="left", padx=10)
        self.marks_semester = ctk.CTkComboBox(sem_frame, values=["1", "2", "3", "4", "5", "6", "7", "8"], width=100)
        self.marks_semester.pack(side="left", padx=10)

        self.marks_entry_frame = ctk.CTkFrame(self.content_frame)
        self.marks_entries = {}

        def load_courses():
            semester = self.marks_semester.get()

            courses = self.db.get_courses_by_semester(self.current_student_id, int(semester))

            if not courses:
                messagebox.showwarning("Warning",
                                       f"No subjects found for Semester {semester}!\nPlease add subjects first.")
                return

            for widget in self.marks_entry_frame.winfo_children():
                widget.destroy()

            self.marks_entry_frame.pack(fill="both", expand=True, pady=20, padx=50)

            ctk.CTkLabel(self.marks_entry_frame, text=f"Semester {semester} Marks Entry",
                         font=("Arial", 16, "bold"), text_color="#00AAFF").pack(pady=10)

            self.marks_entries = {}

            for course in courses:
                frame = ctk.CTkFrame(self.marks_entry_frame)
                frame.pack(fill="x", pady=5)

                ctk.CTkLabel(frame, text=f"{course[3]} - {course[4]} (Credits: {course[5]}):",
                             width=400, font=("Arial", 13)).pack(side="left", padx=10)

                entry = ctk.CTkEntry(frame, width=120, font=("Arial", 13))
                entry.pack(side="left", padx=10)
                self.marks_entries[course[3]] = (entry, course[5])

            def save_all_marks():
                semester = int(self.marks_semester.get())

                for course_code, (entry, credits) in self.marks_entries.items():
                    marks_str = entry.get()
                    if marks_str:
                        try:
                            marks = float(marks_str)
                            if 0 <= marks <= 100:
                                grade, grade_point = UniversityCalculator.calculate_grade_and_point(marks)
                                self.db.save_result(self.current_student_id, semester, course_code, marks, grade,
                                                    grade_point)
                            else:
                                messagebox.showerror("Error", f"Marks for {course_code} must be 0-100!")
                                return
                        except ValueError:
                            messagebox.showerror("Error", f"Invalid marks for {course_code}!")
                            return
                    else:
                        messagebox.showerror("Error", f"Please enter marks for {course_code}!")
                        return

                # Calculate SGPA & CGPA
                sgpa, cgpa = self.db.calculate_sgpa_cgpa(self.current_student_id, semester)
                messagebox.showinfo("Success",
                                    f"✅ Results saved for Semester {semester}!\n\n📊 SGPA: {sgpa}\n📈 CGPA: {cgpa}")

                # Clear entries
                for entry, _ in self.marks_entries.values():
                    entry.delete(0, 'end')

            save_btn = ctk.CTkButton(self.marks_entry_frame, text="SAVE ALL MARKS", command=save_all_marks,
                                     font=("Arial", 14, "bold"), height=40, fg_color="#00AA00")
            save_btn.pack(pady=20)

        load_btn = ctk.CTkButton(sem_frame, text="Load Subjects", command=load_courses, fg_color="#2196F3")
        load_btn.pack(side="left", padx=20)

    def show_result_tab(self):
        self.clear_content()

        ctk.CTkLabel(self.content_frame, text="📊 VIEW RESULT",
                     font=("Arial", 24, "bold"), text_color="#00FF00").pack(pady=20)

        search_frame = ctk.CTkFrame(self.content_frame)
        search_frame.pack(pady=30)

        ctk.CTkLabel(search_frame, text="Semester (1-8):", font=("Arial", 14)).pack(side="left", padx=10)
        self.view_semester = ctk.CTkComboBox(search_frame, values=["1", "2", "3", "4", "5", "6", "7", "8"], width=80)
        self.view_semester.pack(side="left", padx=10)

        def show_result():
            semester = self.view_semester.get()

            results = self.db.get_results_by_semester(self.current_student_id, int(semester))

            if not results:
                messagebox.showwarning("Warning", f"No results found for Semester {semester}!")
                return

            # Create result window
            result_window = ctk.CTkToplevel(self.app)
            result_window.title(f"Result - {self.current_student_name} - Semester {semester}")
            result_window.geometry("1000x750")

            main_frame = ctk.CTkScrollableFrame(result_window)
            main_frame.pack(fill="both", expand=True, padx=20, pady=20)

            # Header
            ctk.CTkLabel(main_frame, text=f"📄 SEMESTER {semester} RESULT REPORT",
                         font=("Arial", 22, "bold"), text_color="#00FF00").pack(pady=10)

            # Student Info
            info_frame = ctk.CTkFrame(main_frame, corner_radius=10)
            info_frame.pack(fill="x", pady=10)

            ctk.CTkLabel(info_frame, text="👨‍🎓 STUDENT INFORMATION", font=("Arial", 16, "bold")).pack(pady=10)

            info_grid = ctk.CTkFrame(info_frame, fg_color="transparent")
            info_grid.pack(pady=5)

            info_data = [
                ("Name:", self.current_student_name),
                ("Student ID:", self.current_student_id),
                ("Department:", self.current_student_data[3]),
                ("Batch:", self.current_student_data[4]),
                ("Semester:", semester)
            ]

            for i, (label, value) in enumerate(info_data):
                ctk.CTkLabel(info_grid, text=label, font=("Arial", 13, "bold")).grid(row=i, column=0, sticky="e",
                                                                                     padx=10, pady=5)
                ctk.CTkLabel(info_grid, text=value, font=("Arial", 13)).grid(row=i, column=1, sticky="w", padx=10,
                                                                             pady=5)

            # Marks Table
            marks_frame = ctk.CTkFrame(main_frame, corner_radius=10)
            marks_frame.pack(fill="x", pady=10)

            ctk.CTkLabel(marks_frame, text="📊 COURSE RESULTS", font=("Arial", 16, "bold")).pack(pady=10)

            # Table Header
            header_frame = ctk.CTkFrame(marks_frame, fg_color="#333333", corner_radius=5)
            header_frame.pack(fill="x", pady=5, padx=10)

            headers = ["Course Code", "Course Name", "Credits", "Marks", "Grade", "Grade Point"]
            for i, header in enumerate(headers):
                ctk.CTkLabel(header_frame, text=header, width=140, font=("Arial", 12, "bold")).pack(side="left", padx=5,
                                                                                                    pady=8)

            marks_list = []
            total_credits = 0
            earned_credits = 0

            for result in results:
                course_code = result[3]
                course_name = result[7]
                credits = result[8]
                marks = result[4]
                grade = result[5]
                grade_point = result[6]

                marks_list.append(marks)
                total_credits += credits
                if grade != 'F':
                    earned_credits += credits

                row_frame = ctk.CTkFrame(marks_frame, fg_color="transparent")
                row_frame.pack(fill="x", pady=2, padx=10)

                # Color coding for marks
                if marks >= 80:
                    color = "#00FF00"
                elif marks >= 60:
                    color = "#AAFF00"
                elif marks >= 40:
                    color = "#FFFF00"
                else:
                    color = "#FF4444"

                ctk.CTkLabel(row_frame, text=course_code, width=140).pack(side="left", padx=5)
                ctk.CTkLabel(row_frame, text=course_name[:30], width=140).pack(side="left", padx=5)
                ctk.CTkLabel(row_frame, text=str(credits), width=140).pack(side="left", padx=5)
                ctk.CTkLabel(row_frame, text=str(marks), width=140, text_color=color).pack(side="left", padx=5)
                ctk.CTkLabel(row_frame, text=grade, width=140, font=("Arial", 13, "bold")).pack(side="left", padx=5)
                ctk.CTkLabel(row_frame, text=str(grade_point), width=140).pack(side="left", padx=5)

            # Get SGPA and CGPA
            sgpa, cgpa = self.db.calculate_sgpa_cgpa(self.current_student_id, int(semester))

            # Summary
            summary_frame = ctk.CTkFrame(main_frame, corner_radius=10, fg_color="#1a1a2e")
            summary_frame.pack(fill="x", pady=10)

            ctk.CTkLabel(summary_frame, text="📈 SEMESTER SUMMARY", font=("Arial", 16, "bold")).pack(pady=10)

            summary_grid = ctk.CTkFrame(summary_frame, fg_color="transparent")
            summary_grid.pack(pady=10)

            summary_data = [
                ("Total Credits:", f"{total_credits}"),
                ("Earned Credits:", f"{earned_credits}"),
                ("SGPA:", f"{sgpa}"),
                ("CGPA:", f"{cgpa}"),
                ("Grade:", UniversityCalculator.get_grade_description(sgpa)),
                ("Status:", "PASSED" if sgpa >= 2.00 else "FAILED")
            ]

            for i, (label, value) in enumerate(summary_data):
                ctk.CTkLabel(summary_grid, text=label, font=("Arial", 13, "bold")).grid(row=i, column=0, sticky="e",
                                                                                        padx=10, pady=5)

                if label in ["SGPA:", "CGPA:"]:
                    try:
                        val_float = float(value)
                        if val_float >= 3.00:
                            color = "#00FF00"
                        elif val_float >= 2.00:
                            color = "#FFFF00"
                        else:
                            color = "#FF4444"
                    except:
                        color = "#FFFFFF"
                    ctk.CTkLabel(summary_grid, text=value, font=("Arial", 13, "bold"), text_color=color).grid(row=i,
                                                                                                              column=1,
                                                                                                              sticky="w",
                                                                                                              padx=10,
                                                                                                              pady=5)
                elif label == "Status:":
                    color = "#00FF00" if value == "PASSED" else "#FF4444"
                    ctk.CTkLabel(summary_grid, text=value, font=("Arial", 13, "bold"), text_color=color).grid(row=i,
                                                                                                              column=1,
                                                                                                              sticky="w",
                                                                                                              padx=10,
                                                                                                              pady=5)
                else:
                    ctk.CTkLabel(summary_grid, text=value, font=("Arial", 13)).grid(row=i, column=1, sticky="w",
                                                                                    padx=10, pady=5)

            close_btn = ctk.CTkButton(main_frame, text="Close", command=result_window.destroy,
                                      font=("Arial", 14), height=35, width=150, fg_color="#FF4444")
            close_btn.pack(pady=20)

        view_btn = ctk.CTkButton(search_frame, text="VIEW RESULT", command=show_result,
                                 font=("Arial", 14), height=40, fg_color="#2196F3")
        view_btn.pack(side="left", padx=20)

    def show_transcript_tab(self):
        self.clear_content()

        ctk.CTkLabel(self.content_frame, text="📈 FULL TRANSCRIPT",
                     font=("Arial", 24, "bold"), text_color="#00FF00").pack(pady=20)

        def show_transcript():
            gpa_history = self.db.get_gpa_history(self.current_student_id)
            all_results = self.db.get_all_results(self.current_student_id)

            if not gpa_history:
                messagebox.showwarning("Warning", "No results found!")
                return

            # Create transcript window
            transcript_window = ctk.CTkToplevel(self.app)
            transcript_window.title(f"Transcript - {self.current_student_name}")
            transcript_window.geometry("1000x800")

            main_frame = ctk.CTkScrollableFrame(transcript_window)
            main_frame.pack(fill="both", expand=True, padx=20, pady=20)

            # Header
            ctk.CTkLabel(main_frame, text="🏛️ ACADEMIC TRANSCRIPT",
                         font=("Arial", 26, "bold"), text_color="#00FF00").pack(pady=10)

            ctk.CTkLabel(main_frame, text="UNIVERSITY RESULT MANAGEMENT SYSTEM",
                         font=("Arial", 14)).pack()

            ctk.CTkLabel(main_frame, text="=" * 60, font=("Arial", 12)).pack(pady=10)

            # Student Info
            info_frame = ctk.CTkFrame(main_frame, corner_radius=10)
            info_frame.pack(fill="x", pady=10)

            ctk.CTkLabel(info_frame, text="📋 STUDENT PROFILE", font=("Arial", 16, "bold")).pack(pady=10)

            info_grid = ctk.CTkFrame(info_frame, fg_color="transparent")
            info_grid.pack(pady=5)

            info_data = [
                ("Student Name:", self.current_student_name),
                ("Student ID:", self.current_student_id),
                ("Department:", self.current_student_data[3]),
                ("Batch:", self.current_student_data[4]),
                ("Email:", self.current_student_data[5]),
                ("Phone:", self.current_student_data[6])
            ]

            for i, (label, value) in enumerate(info_data):
                ctk.CTkLabel(info_grid, text=label, font=("Arial", 13, "bold")).grid(row=i, column=0, sticky="e",
                                                                                     padx=10, pady=5)
                ctk.CTkLabel(info_grid, text=value, font=("Arial", 13)).grid(row=i, column=1, sticky="w", padx=10,
                                                                             pady=5)

            # Semester-wise Results
            for sem in range(1, 9):
                sem_results = [r for r in all_results if r[0] == sem]
                sem_gpa = [g for g in gpa_history if g[0] == sem]

                if sem_results:
                    sem_frame = ctk.CTkFrame(main_frame, corner_radius=10)
                    sem_frame.pack(fill="x", pady=10)

                    ctk.CTkLabel(sem_frame, text=f"📚 SEMESTER {sem}",
                                 font=("Arial", 16, "bold"), text_color="#00AAFF").pack(pady=5)

                    # Table for this semester
                    table_frame = ctk.CTkFrame(sem_frame)
                    table_frame.pack(fill="x", pady=5, padx=10)

                    # Header
                    header_frame = ctk.CTkFrame(table_frame, fg_color="#333333", corner_radius=3)
                    header_frame.pack(fill="x", pady=2)

                    headers = ["Course Code", "Course Name", "Credits", "Marks", "Grade", "GP"]
                    for i, header in enumerate(headers):
                        ctk.CTkLabel(header_frame, text=header, width=130, font=("Arial", 11, "bold")).pack(side="left",
                                                                                                            padx=3,
                                                                                                            pady=5)

                    for result in sem_results:
                        row_frame = ctk.CTkFrame(table_frame, fg_color="transparent")
                        row_frame.pack(fill="x", pady=1)

                        ctk.CTkLabel(row_frame, text=result[3], width=130, font=("Arial", 11)).pack(side="left", padx=3)
                        ctk.CTkLabel(row_frame, text=result[7][:25], width=130, font=("Arial", 11)).pack(side="left",
                                                                                                         padx=3)
                        ctk.CTkLabel(row_frame, text=str(result[8]), width=130, font=("Arial", 11)).pack(side="left",
                                                                                                         padx=3)

                        marks = result[4]
                        if marks >= 80:
                            color = "#00FF00"
                        elif marks >= 60:
                            color = "#AAFF00"
                        elif marks >= 40:
                            color = "#FFFF00"
                        else:
                            color = "#FF4444"
                        ctk.CTkLabel(row_frame, text=str(marks), width=130, font=("Arial", 11), text_color=color).pack(
                            side="left", padx=3)
                        ctk.CTkLabel(row_frame, text=result[5], width=130, font=("Arial", 11, "bold")).pack(side="left",
                                                                                                            padx=3)
                        ctk.CTkLabel(row_frame, text=str(result[6]), width=130, font=("Arial", 11)).pack(side="left",
                                                                                                         padx=3)

                    if sem_gpa:
                        sgpa, cgpa = sem_gpa[0][1], sem_gpa[0][2]
                        summary_frame = ctk.CTkFrame(sem_frame, fg_color="#1a1a2e", corner_radius=5)
                        summary_frame.pack(fill="x", pady=5, padx=10)

                        ctk.CTkLabel(summary_frame,
                                     text=f"SGPA: {sgpa}  |  CGPA: {cgpa}  |  Grade: {UniversityCalculator.get_grade_description(sgpa)}",
                                     font=("Arial", 12, "bold"), text_color="#00FF00").pack(pady=5)

            # Final CGPA
            final_cgpa = gpa_history[-1][2] if gpa_history else 0
            final_frame = ctk.CTkFrame(main_frame, corner_radius=10, fg_color="#00AA00")
            final_frame.pack(fill="x", pady=15)

            ctk.CTkLabel(final_frame,
                         text=f"🎓 FINAL CGPA: {final_cgpa}  |  CLASS: {UniversityCalculator.get_class_rank(final_cgpa)}",
                         font=("Arial", 18, "bold"), text_color="#FFFFFF").pack(pady=15)

            close_btn = ctk.CTkButton(main_frame, text="Close Transcript", command=transcript_window.destroy,
                                      font=("Arial", 14), height=35, fg_color="#FF4444")
            close_btn.pack(pady=10)

        generate_btn = ctk.CTkButton(self.content_frame, text="GENERATE TRANSCRIPT", command=show_transcript,
                                     font=("Arial", 14), height=40, width=250, fg_color="#00AA00")
        generate_btn.pack(pady=50)

    def run(self):
        self.app.mainloop()


if __name__ == "__main__":
    app = LoginApp()
    app.run()