class Student:

    def __init__(self, roll_no, name, age, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.marks = marks


class StudentManagementSystem:

    def __init__(self):
        self.students = {}      # Dictionary for O(1) operations
        self.total_marks = 0    # Total marks for average calculation

    def add_student(self):

        while True:

            try:
                roll_no = int(input("Enter Roll Number: "))
                name = input("Enter Name: ").strip()
                age = int(input("Enter Age: "))
                marks = float(input("Enter Marks: "))

                if roll_no <= 0:
                    print("Roll Number must be greater than 0.")
                    continue

                if roll_no in self.students:
                    print("Roll Number already exists.")
                    continue

                if name == "":
                    print("Name cannot be empty.")
                    continue

                if not name.replace(" ", "").isalpha():
                    print("Name must contain only letters.")
                    continue

                if age <= 0:
                    print("Age must be greater than 0.")
                    continue

                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100.")
                    continue

                student = Student(roll_no, name, age, marks)

                self.students[roll_no] = student
                self.total_marks += marks

                print("Student Added Successfully!")
                break

            except ValueError:
                print("Invalid Input. Please Try Again.")

    def display_students(self):

        if not self.students:
            print("No Students Found!")
            return

        print("\nStudent Records")
        print("-" * 40)

        for i, student in enumerate(self.students.values(), start=1):

            print(f"Student {i}")
            print(f"Roll No : {student.roll_no}")
            print(f"Name    : {student.name}")
            print(f"Age     : {student.age}")
            print(f"Marks   : {student.marks}")
            print("-" * 40)

    def search_student(self):

        try:
            roll_no = int(input("Enter Roll Number to Search: "))

            if roll_no in self.students:

                student = self.students[roll_no]

                print("\nStudent Found!")
                print(f"Roll No : {student.roll_no}")
                print(f"Name    : {student.name}")
                print(f"Age     : {student.age}")
                print(f"Marks   : {student.marks}")

            else:
                print("Student Not Found!")

        except ValueError:
            print("Invalid Roll Number.")

    def update_student(self):

        try:
            roll_no = int(input("Enter Roll Number to Update: "))

            if roll_no not in self.students:
                print("Student Not Found!")
                return

            student = self.students[roll_no]

            new_roll_no = int(input("Enter New Roll Number: "))
            new_name = input("Enter New Name: ").strip()
            new_age = int(input("Enter New Age: "))
            new_marks = float(input("Enter New Marks: "))

            if new_roll_no <= 0:
                print("Roll Number must be greater than 0.")
                return

            if new_roll_no != roll_no and new_roll_no in self.students:
                print("Roll Number already exists.")
                return

            if new_name == "":
                print("Name cannot be empty.")
                return

            if not new_name.replace(" ", "").isalpha():
                print("Name must contain only letters.")
                return

            if new_age <= 0:
                print("Age must be greater than 0.")
                return

            if new_marks < 0 or new_marks > 100:
                print("Marks must be between 0 and 100.")
                return

            self.total_marks = self.total_marks - student.marks + new_marks

            if new_roll_no != roll_no:
                del self.students[roll_no]
                self.students[new_roll_no] = student

            student.roll_no = new_roll_no
            student.name = new_name
            student.age = new_age
            student.marks = new_marks

            print("Record Updated Successfully!")

        except ValueError:
            print("Invalid Input.")

    def delete_student(self):

        try:
            roll_no = int(input("Enter Roll Number to Delete: "))

            if roll_no in self.students:

                student = self.students[roll_no]

                self.total_marks -= student.marks

                del self.students[roll_no]

                print("Student Deleted Successfully!")

            else:
                print("Student Not Found!")

        except ValueError:
            print("Invalid Roll Number.")

    def calculate_average(self):

        if not self.students:
            print("No Students Available!")
            return

        average = self.total_marks / len(self.students)

        print("Average Marks:", round(average, 2))


class Menu:

    def __init__(self):
        self.sms = StudentManagementSystem()

    def run(self):

        while True:

            print("\n===== STUDENT MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. Display Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Calculate Average")
            print("7. Exit")

            choice = input("Enter Choice: ")

            if choice == "1":
                self.sms.add_student()

            elif choice == "2":
                self.sms.display_students()

            elif choice == "3":
                self.sms.search_student()

            elif choice == "4":
                self.sms.update_student()

            elif choice == "5":
                self.sms.delete_student()

            elif choice == "6":
                self.sms.calculate_average()

            elif choice == "7":
                print("Thank You!")
                break

            else:
                print("Invalid Choice!")


if __name__ == "__main__":

    menu = Menu()
    menu.run()