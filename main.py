import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "students.json"

SUBJECTS = ["Mathematics", "Chemistry", "Physics"]
PASS_MARK = 35

def load_students():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return []

    if not isinstance(data, list):
        return []

    return data


def save_students(students):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(students, f, indent=2)

        return True

    except OSError as error:
        print("Error saving data", error)
        return False


def get_valid_name():
    while True:
        name = input("Enter the name: ").strip()

        if name:
            return name
        
        print("Name cannot be empty. Try again")


def get_valid_roll_no():
    while True:
        try:
            roll_no = int(input("Enter roll no: ").strip())

            if roll_no > 0:
                return roll_no
            print("Roll number cannot be negative")

        except ValueError:
            print("Please enter a valid roll number")


def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter the marks of {subject}:"))

            if 0<= marks <=100:
                return marks  
            
            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter valid marks.")


def get_all_marks():
    marks = {}

    for subject in SUBJECTS:
        marks[subject] = get_valid_marks(subject)

    return marks



def calculate_total(student):
    return sum(student["marks"].values())



def calculate_percentage(student):
    total = calculate_total(student)
    maximum_marks = len(SUBJECTS) * 100

    return (total/maximum_marks) * 100



def calculate_result(student):
    for marks in student["marks"].values():
        if marks < PASS_MARK:
            return "Fail"

        return "Pass"


def display_student(student):
    print("------------------------------")
    print("Roll Number:", student["roll_no"])
    print("Name:", student["name"])

    for subject, marks in student["marks"].items():
        print(subject + ":", marks)

    print("Total:", calculate_total(student), "/300")
    print("Percentage:" , round(calculate_percentage(student),2), "%")
    print("Result:", calculate_result(student))



def add_student(students):
    print("\n----ADD STUDENT----")

    roll_no = get_valid_roll_no()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Error.Roll number already exists.")
            return 

    name = get_valid_name()
    marks = get_all_marks()

    new_student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(new_student)

    if save_students(students):
        print("Student added successfully")
    else: 
        students.pop()    



def view_students(students):
    print("\n---- VIEW STUDENT----")

    if not students:
        print("Students record not found.")

    for student in students:
        display_student(student)



def search_student(students):
    print("\n---- SEARCH STUDENT----")

    roll_no = get_valid_roll_no()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found")
            display_student(student)
            return


    print("Student not found.")



def update_student(students):
    print("\n---- UPDATE STUDENT----")

    roll_no = get_valid_roll_no()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found.")

            print("\n--Enter updated details--")

            old_name = student["name"]
            old_marks = student["marks"]

            student["name"] = get_valid_name()
            student["marks"] = get_all_marks().copy()

            if save_students(students):
                print("Student updated successfully")
            else:
                student["name"] = old_name
                student["marks"] = old_marks

            return    

    print("Student not found.")



def delete_student(students):
    print("\n--- DELETE STUDENT---")

    roll_no = get_valid_roll_no()
    
    for index, student in enumerate(students):
        if student["roll_no"] == roll_no:
    
            print("Student found!")
            display_student(student)

            confirmation = input("Are you sure you want to delete this student? (y/n): ").strip().lower()

            if confirmation not in ("y", "yes"):
                print("Student deleteion cancelled.")
                return 

            removed_student = students.pop(index)

            if save_students(students):
                print("Saving was successfull.")
            else:
                students.insert(index, removed_student)

            return

    print("Student not found.")



def show_topper(students):
    print("\n--- CLASS TOPPER ---")

    if not students:
        print("No student records found.")
        return

    highest_total = max(calculate_total(student) for student in students)

    toppers = [
        student for student in students
        if calculate_total(student) == highest_total
    ]

    for student in toppers:
        print("\nClass Topper:")
        display_student(student)



def main():
    students = load_students()

    if students is None:
        print("Cannot start because student data could not be loaded.")
        return

    if not DATA_FILE.exists():
        if not save_students(students):
            return

    while True:
        print("\n===== STUDENT MARKS MANAGER =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Show Class Topper")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            show_topper(students)

        elif choice == "7":
            print("Thank you for using Student Marks Manager!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()