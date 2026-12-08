# Student Grade Manager
# Week 1 - Day 2 Assignment

# Store student records in a list.
# Each student is a dictionary containing a name and a mark.
students = []


def get_grade(mark):
    """Return the grade for a mark between 0 and 100."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    """Ask for a student's details, validate them, and save the record."""
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty. Please try again.")
        return

    mark_text = input("Enter marks (0-100): ").strip()

    try:
        mark = int(mark_text)
    except ValueError:
        print("Invalid mark. Please enter a whole number, such as 85.")
        return

    if mark < 0 or mark > 100:
        print("Marks must be between 0 and 100. Student was not added.")
        return

    students.append({"name": name, "mark": mark})
    print(f"{name} was added successfully.")


def show_results():
    """Display the student table and class statistics."""
    if not students:
        print("No students have been added yet.")
        return

    print("\n{:<20} {:>8} {:>8}".format("Name", "Mark", "Grade"))
    print("-" * 38)

    marks = []
    for student in students:
        name = student["name"]
        mark = student["mark"]
        grade = get_grade(mark)
        marks.append(mark)
        print("{:<20} {:>8} {:>8}".format(name, mark, grade))

    print("-" * 38)
    average = sum(marks) / len(marks)
    print(f"Average: {average:.1f}")
    print(f"Highest: {max(marks)}")
    print(f"Lowest:  {min(marks)}")


def main():
    """Run the menu until the user chooses to quit."""
    while True:
        print("\n===== Student Grade Manager =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Thank you for using Student Grade Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram stopped. Goodbye!")
