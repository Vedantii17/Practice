import datetime
import threading
import time
import grade  # Q8: Importing custom grade.py module


class Student:
    # Q1: Constructor with Roll No, Name + Q7: datetime admission date
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0  # Private variable for encapsulation
        self.admission_date = datetime.date.today()  # Q7: datetime module

    # Q3: Getter and Setter for Marks + Q6: Exception Handling
    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Invalid marks! Marks must be between 0 and 100.")
        self.__marks = marks

    # Q4: Calculate Grade using method (calling grade.py module)
    def calculate_grade(self):
        return grade.get_grade(self.__marks)

    # Q2: Display details
    def display(self):
        print(f"Roll No: {self.roll_no} | Name: {self.name} | Marks: {self.__marks} | Grade: {self.calculate_grade()} | Admission: {self.admission_date}")


# Q9: Inheritance & Method Overriding
class MeritStudent(Student):
    def calculate_grade(self):
        # Overrides parent method with stricter merit criteria
        if self.get_marks() >= 85:
            return "Distinction (Merit)"
        return super().calculate_grade()


# Q5: Department Container Class (Composition)
class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_all_students(self):
        print(f"\n--- {self.dept_name} Department Students ---")
        for s in self.students:
            s.display()


# Q10: Multithreading function using sleep()
def generate_report(dept):
    print("\nGenerating department report...")
    time.sleep(2)  # Simulates processing delay
    dept.show_all_students()
    print("Report generation complete!")


# --- Main Execution ---
if __name__ == "__main__":
    dept = Department("Computer Applications")

    # Q6: Exception Handling around user input
    try:
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        s1 = Student(roll, name)
        s1.set_marks(marks)
        dept.add_student(s1)

        # Adding a MeritStudent to demonstrate Q9 inheritance/overriding
        s2 = MeritStudent(102, "Ananya")
        s2.set_marks(88)
        dept.add_student(s2)

        # Q10: Create thread, start it, and wait using join()
        report_thread = threading.Thread(target=generate_report, args=(dept,))
        report_thread.start()
        report_thread.join()

    except ValueError as e:
        print("Error:", e)