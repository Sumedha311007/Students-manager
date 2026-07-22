Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import json
import os

FILE_NAME = "students.json"


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                try:
                    self.students = json.load(file)
                except json.JSONDecodeError:
                    self.students = []

    def save_data(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, name, age, course):
        student = {
            "Name": name,
            "Age": age,
            "Course": course
        }
        self.students.append(student)
        self.save_data()
        print("\n✅ Student added successfully!")

    def display_students(self):
        if not self.students:
            print("\nNo students found.")
            return

        print("\n------ Student Records ------")
        for i, student in enumerate(self.students, start=1):
            print(f"\nStudent {i}")
            for key, value in student.items():
                print(f"{key}: {value}")

    def search_student(self, name):
        found = False
        for student in self.students:
            if student["Name"].lower() == name.lower():
                print("\nStudent Found:")
                for key, value in student.items():
                    print(f"{key}: {value}")
                found = True
                break

        if not found:
            print("\nStudent not found.")

    def delete_student(self, name):
        for student in self.students:
            if student["Name"].lower() == name.lower():
                self.students.remove(student)
                self.save_data()
                print("\n🗑️ Student deleted successfully!")
                return
        print("\nStudent not found.")


... def menu():
...     manager = StudentManager()
... 
...     while True:
...         print("\n===== Student Management System =====")
...         print("1. Add Student")
...         print("2. View Students")
...         print("3. Search Student")
...         print("4. Delete Student")
...         print("5. Exit")
... 
...         choice = input("\nEnter your choice: ")
... 
...         if choice == "1":
...             name = input("Name: ")
...             age = input("Age: ")
...             course = input("Course: ")
...             manager.add_student(name, age, course)
... 
...         elif choice == "2":
...             manager.display_students()
... 
...         elif choice == "3":
...             name = input("Enter student name: ")
...             manager.search_student(name)
... 
...         elif choice == "4":
...             name = input("Enter student name to delete: ")
...             manager.delete_student(name)
... 
...         elif choice == "5":
...             print("\nThank you for using Student Manager!")
...             break
... 
...         else:
...             print("\nInvalid choice. Please try again.")
... 
... 
... if __name__ == "__main__":
