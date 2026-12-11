#Amanda Davis
#CIS261
#WK10 VIBE Coding

# Student Grade Calculator

class Student:
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.student_id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_letter_grade()

    def calculate_average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    def calculate_letter_grade(self):
        if self.average >= 90:
            return "A"
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        else:
            return "F"

def add_student(student_records):
    print("\nAdd New Student")

    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    test1 = float(input("Enter Test 1 score: "))
    test2 = float(input("Enter Test 2 score: "))
    test3 = float(input("Enter Test 3 score: "))

    student = Student(name, student_id, test1, test2, test3)

    student_records.append(student)

    print("Student added successfully!")


def display_all_students(student_records):
    if len(student_records) == 0:
        print("\nNo student records found.")
        return

    print("\nStudent Records")
    print("-" * 90)

    print(
        f"{'Name':<20}"
        f"{'ID':<15}"
        f"{'Test1':<10}"
        f"{'Test2':<10}"
        f"{'Test3':<10}"
        f"{'Average':<10}"
        f"{'Grade':<10}"
    )

    print("-" * 90)

    for student in student_records:
        print(
            f"{student.name:<20}"
            f"{student.student_id:<15}"
            f"{student.test1:<10.2f}"
            f"{student.test2:<10.2f}"
            f"{student.test3:<10.2f}"
            f"{student.average:<10.2f}"
            f"{student.grade:<10}"
        )


def calculate_class_statistics(student_records):
    if len(student_records) == 0:
        print("\nNo student records available.")
        return

    averages = [student.average for student in student_records]

    highest_average = max(averages)
    lowest_average = min(averages)
    class_average = sum(averages) / len(averages)

    print("\nClass Statistics")
    print("-" * 30)
    print(f"Highest Average: {highest_average:.2f}")
    print(f"Lowest Average: {lowest_average:.2f}")
    print(f"Class Average: {class_average:.2f}")


def search_student(student_records):
    if len(student_records) == 0:
        print("\nNo student records available.")
        return

    search_name = input("Enter student name to search: ").lower()

    found = False

    for student in student_records:
        if student.name.lower() == search_name:
            print("\nStudent Found")
            print("-" * 30)
            print(f"Name: {student.name}")
            print(f"ID: {student.student_id}")
            print(f"Test 1: {student.test1:.2f}")
            print(f"Test 2: {student.test2:.2f}")
            print(f"Test 3: {student.test3:.2f}")
            print(f"Average: {student.average:.2f}")
            print(f"Grade: {student.grade}")

            found = True

    if not found:
        print("Student not found.")


def save_records_to_file(student_records, filename):
    with open(filename, "w") as file:
        for student in student_records:
            file.write(
                f"{student.name}|"
                f"{student.student_id}|"
                f"{student.test1}|"
                f"{student.test2}|"
                f"{student.test3}\n"
            )


def load_records_from_file(filename):
    student_records = []

    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 5:
                    student = Student(
                        parts[0],
                        parts[1],
                        float(parts[2]),
                        float(parts[3]),
                        float(parts[4])
                    )

                    student_records.append(student)

    except FileNotFoundError:
        print("No existing file found. Starting with empty records.")

    return student_records


def display_menu():
    print("\nStudent Grade Calculator")
    print("1 - Add New Student")
    print("2 - Display All Students")
    print("3 - Class Statistics")
    print("4 - Search Student")
    print("5 - Save and Exit")
    print("ESC - Exit")


def main():
    filename = "student_grades.txt"

    student_records = load_records_from_file(filename)

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(student_records)
            save_records_to_file(student_records, filename)

        elif choice == "2":
            display_all_students(student_records)

        elif choice == "3":
            calculate_class_statistics(student_records)

        elif choice == "4":
            search_student(student_records)

        elif choice.upper() == "ESC":
            save_records_to_file(student_records, filename)
            print("Student records saved.")
            print("Goodbye!")
            break

        elif choice == "5":
            save_records_to_file(student_records, filename)
            print("Student records saved successfully.")
            print("Goodbye!")
            break

        else:
            print("Invalid menu option.")


if __name__ == "__main__":
    main()        