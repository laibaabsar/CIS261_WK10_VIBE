"""Student Grade Calculator

This program manages student records, calculates averages and letter grades,
loads data from student_grades.txt at startup, and saves updates on exit.
"""

import os

DATA_FILE = "student_grades.txt"


def calculate_average(test1, test2, test3):
    return round((test1 + test2 + test3) / 3, 2)


def calculate_letter_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_records(filename):
    students = []
    if not os.path.exists(filename):
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: Skipping malformed line {line_number} in {filename}.")
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    students.append({
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    })
                except ValueError:
                    print(f"Warning: Invalid numeric values on line {line_number} in {filename}. Skipping record.")
    except OSError as error:
        print(f"Error loading records from {filename}: {error}")
    return students


def save_records(filename, students):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|{student['test2']:.2f}|{student['test3']:.2f}|{student['average']:.2f}|{student['grade']}\n"
                )
    except OSError as error:
        print(f"Error saving records to {filename}: {error}")
    else:
        print(f"Records saved to {filename}.")


def prompt_float(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value.lower() == "esc":
            return None
        try:
            return float(value)
        except ValueError:
            print("Invalid input. Please enter a number or type ESC to return to the menu.")


def add_student(students):
    print("\nAdd New Student Record")
    name = input("Student name (or ESC to cancel): ").strip()
    if name.lower() == "esc":
        return
    student_id = input("Student ID (or ESC to cancel): ").strip()
    if student_id.lower() == "esc":
        return

    test1 = prompt_float("Test 1 score: ")
    if test1 is None:
        return
    test2 = prompt_float("Test 2 score: ")
    if test2 is None:
        return
    test3 = prompt_float("Test 3 score: ")
    if test3 is None:
        return

    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)

    students.append({
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    })
    print(f"Student {name} added with average {average:.2f} and grade {grade}.")


def display_students(students):
    if not students:
        print("\nNo student records available.")
        return

    print("\nStudent Records")
    line = "=" * 86
    print(line)
    print(
        f"{'Name':<20} | {'ID':<12} | {'Test 1':>7} | {'Test 2':>7} | {'Test 3':>7} | {'Average':>8} | {'Grade':>5}"
    )
    print(line)
    for student in students:
        print(
            f"{student['name']:<20} | {student['id']:<12} | {student['test1']:7.2f} | {student['test2']:7.2f} | {student['test3']:7.2f} | {student['average']:8.2f} | {student['grade']:>5}"
        )
    print(line)


def class_statistics(students):
    if not students:
        print("\nNo student records to calculate statistics.")
        return

    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_avg = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average : {lowest:.2f}")
    print(f"Class average  : {class_avg:.2f}")


def search_student(students):
    if not students:
        print("\nNo student records available to search.")
        return

    query = input("Enter student name to search (or ESC to cancel): ").strip()
    if query.lower() == "esc":
        return

    found = [student for student in students if query.lower() in student["name"].lower()]
    if not found:
        print(f"No students found matching '{query}'.")
        return

    print(f"\nFound {len(found)} student(s):")
    print("=" * 86)
    print(
        f"{'Name':<20} | {'ID':<12} | {'Test 1':>7} | {'Test 2':>7} | {'Test 3':>7} | {'Average':>8} | {'Grade':>5}"
    )
    print("=" * 86)
    for student in found:
        print(
            f"{student['name']:<20} | {student['id']:<12} | {student['test1']:7.2f} | {student['test2']:7.2f} | {student['test3']:7.2f} | {student['average']:8.2f} | {student['grade']:>5}"
        )
    print("=" * 86)


def main():
    students = load_records(DATA_FILE)
    print("Welcome to the Student Grade Calculator.")
    print("Loaded {} student records.".format(len(students)))

    while True:
        print("\nMenu")
        print("1. Add new student record")
        print("2. Display all student records")
        print("3. Display class statistics")
        print("4. Search student by name")
        print("5. Save records")
        print("ESC. Exit program")

        choice = input("Choose an option: ").strip()
        if choice.lower() == "esc":
            print("Exiting program...")
            save_records(DATA_FILE, students)
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_records(DATA_FILE, students)
        else:
            print("Invalid selection. Please enter 1-5 or type ESC to exit.")


if __name__ == "__main__":
    main()
