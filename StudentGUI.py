import tkinter as tk
from tkinter import messagebox
from Student import Student


class StudentGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("450x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f2f5")

        # Title
        title = tk.Label(
            root,
            text="Student Information",
            font=("Arial", 20, "bold"),
            bg="#f0f2f5"
        )
        title.pack(pady=25)

        # Input fields
        self.id_entry = self.create_field("Student ID:")
        self.name_entry = self.create_field("Student Name:")
        self.age_entry = self.create_field("Student Age:")
        self.gpa_entry = self.create_field("Student GPA:")

        # Add Student button
        add_button = tk.Button(
            root,
            text="Add Student",
            font=("Arial", 12, "bold"),
            bg="#2878d0",
            fg="white",
            width=20,
            command=self.add_student
        )
        add_button.pack(pady=20)

        # Result area
        self.result_label = tk.Label(
            root,
            text="Student information will appear here.",
            font=("Arial", 10),
            bg="#f0f2f5",
            justify="left"
        )
        self.result_label.pack(pady=10)

    def create_field(self, label_text):

        frame = tk.Frame(self.root, bg="#f0f2f5")
        frame.pack(pady=7)

        label = tk.Label(
            frame,
            text=label_text,
            font=("Arial", 11),
            bg="#f0f2f5",
            width=15,
            anchor="w"
        )
        label.pack(side="left")

        entry = tk.Entry(frame, font=("Arial", 11), width=23)
        entry.pack(side="left")

        return entry

    def add_student(self):

        try:
            student_id = int(self.id_entry.get())
            name = self.name_entry.get().strip()
            age = int(self.age_entry.get())
            gpa = float(self.gpa_entry.get())

            if student_id <= 0 or not name or age <= 0 or not 0 <= gpa <= 4.0:
                messagebox.showerror(
                    "Invalid Input",
                    "Please enter valid student information."
                )
                return

            student = Student(student_id, name, age, gpa)

            information = (
                "Student Added Successfully!\n\n"
                f"ID: {student.getStudentId()}\n"
                f"Name: {student.getName()}\n"
                f"Age: {student.getAge()}\n"
                f"GPA: {student.getGpa()}"
            )

            self.result_label.config(text=information)

            messagebox.showinfo("Success", information)

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numbers for ID, Age and GPA."
            )
