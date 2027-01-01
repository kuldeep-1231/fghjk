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


def calculate_total(student):
    return sum(student["marks"].values())


def calculate_percentage(student):
    total = calculate_total(student)
    maximum_marks = len(SUBJECTS) * 100

    return (total / maximum_marks) * 100


def calculate_result(student):
    for marks in student["marks"].values():
        if marks < PASS_MARK:
            return "Fail"

    return "Pass"


def add_student(students, student_data):

    for student in students:
        if student["roll_no"] == student_data["roll_no"]:
            return False

    students.append(student_data)

    if save_students(students):
        return True

    students.pop()
    return False

def get_student(students, roll_no):

    for student in students:
        if student["roll_no"] == roll_no:
            return student 

    return None

def update_student(students, roll_no, updated_data):

    student = get_student(students, roll_no)

    if student is None:
        return False

    old_name = student["name"]
    old_marks = student["marks"].copy()

    student["name"] = updated_data["name"]
    student["marks"] = updated_data["marks"]

    if save_students(students):
        return True

    student["name"] = old_name
    student["marks"] = old_marks

    return False


def delete_student(students, roll_no):

    student = get_student(students, roll_no)

    if student is None:
        return False

    for index, student in enumerate(students):
        if student["roll_no"] == roll_no:
            removed_student = students.pop(index)

            if save_students(students):
                return True

            students.insert(index, removed_student)
            return False
        
    return False

def get_topper(students):

    if not students:
        return None

    highest_total = max(calculate_total(student) for student in students)

    toppers =[
        student for student in students
            if calculate_total(student) == highest_total
    ]
    
    return toppers


def student_response(student):

    student_data = student.copy()

    student_data["total"] = calculate_total(student)
    student_data["percentage"] = round(calculate_percentage(student),2)
    student_data["result"] = calculate_result(student)

    return student_data

    
        




    
        