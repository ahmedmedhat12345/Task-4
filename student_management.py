import json


DATA_FILE = "students.json"


def load_students(filepath=DATA_FILE):
    """Read students from a JSON file and return a list of dicts."""
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def save_students(students, filepath=DATA_FILE):
    """Write the students list to a JSON file."""
    with open(filepath, "w") as f:
        json.dump(students, f, indent=2)


def find_student_by_id(students, student_id):
    """Return the student dict matching the given ID, or None."""
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def add_student(students, filepath=DATA_FILE):
    """Prompt for student details, validate, append, and save."""
    student_id = input("Enter student ID: ").strip()
    if find_student_by_id(students, student_id) is not None:
        print("Error: A student with ID '{}' already exists.".format(student_id))
        return students

    name = input("Enter student name: ").strip()

    while True:
        age_input = input("Enter student age: ").strip()
        try:
            age = int(age_input)
            if age <= 0:
                print("Age must be a positive integer. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Age must be a positive integer. Try again.")

    grade = input("Enter student grade: ").strip()

    student = {"id": student_id, "name": name, "age": age, "grade": grade}
    students.append(student)
    save_students(students, filepath)
    print("Student '{}' added successfully.".format(name))
    return students


def view_students(students):
    """Print all students in a table-like format."""
    if not students:
        print("No students found.")
        return

    header = "{:<10} {:<20} {:<6} {:<6}".format("ID", "Name", "Age", "Grade")
    separator = "-" * len(header)
    print(separator)
    print(header)
    print(separator)
    for s in students:
        print("{:<10} {:<20} {:<6} {:<6}".format(s["id"], s["name"], s["age"], s["grade"]))
    print(separator)


def search_student(students):
    """Prompt for an ID, print and return the matching student or None."""
    student_id = input("Enter student ID to search: ").strip()
    student = find_student_by_id(students, student_id)
    if student is None:
        print("Student not found.")
        return None

    print("Found student:")
    print("  ID:    {}".format(student["id"]))
    print("  Name:  {}".format(student["name"]))
    print("  Age:   {}".format(student["age"]))
    print("  Grade: {}".format(student["grade"]))
    return student


def update_student(students, filepath=DATA_FILE):
    """Prompt for an ID, then let the user update name/age/grade (blank keeps current)."""
    student_id = input("Enter student ID to update: ").strip()
    student = find_student_by_id(students, student_id)
    if student is None:
        print("Student not found.")
        return students

    print("Updating student '{}'. Leave a field blank to keep the current value.".format(student["name"]))

    new_name = input("New name [{}]: ".format(student["name"])).strip()
    if new_name:
        student["name"] = new_name

    new_age_input = input("New age [{}]: ".format(student["age"])).strip()
    if new_age_input:
        try:
            new_age = int(new_age_input)
            if new_age <= 0:
                print("Age must be a positive integer. Keeping current value.")
            else:
                student["age"] = new_age
        except ValueError:
            print("Invalid input for age. Keeping current value.")

    new_grade = input("New grade [{}]: ".format(student["grade"])).strip()
    if new_grade:
        student["grade"] = new_grade

    save_students(students, filepath)
    print("Student '{}' updated successfully.".format(student_id))
    return students


def delete_student(students, filepath=DATA_FILE):
    """Prompt for an ID, remove the matching student, and save."""
    student_id = input("Enter student ID to delete: ").strip()
    student = find_student_by_id(students, student_id)
    if student is None:
        print("Student not found.")
        return students

    students.remove(student)
    save_students(students, filepath)
    print("Student '{}' deleted successfully.".format(student_id))
    return students


def main():
    """Main menu loop."""
    students = load_students()

    menu = (
        "\n--- Student Management System ---\n"
        "1. Add Student\n"
        "2. View Students\n"
        "3. Search Student\n"
        "4. Update Student\n"
        "5. Delete Student\n"
        "6. Exit\n"
    )

    while True:
        print(menu)
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            students = add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            students = update_student(students)
        elif choice == "5":
            students = delete_student(students)
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")



if __name__ == "__main__":
    main()
