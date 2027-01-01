from code import InteractiveConsole
from sre_constants import SUCCESS
from typing import List
from fastapi import FastAPI, HTTPException, status
from models import StudentCreate, StudentResponse, StudentUpdate
from functions import delete_student, load_students, add_student, get_student, update_student, delete_student

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Student Marks Manager API is running"}

@app.post("/students", response_model = StudentResponse, status_code = status.HTTP_201_CREATED)
def create_student(student_data: StudentCreate):

    students = load_students()

    if get_student(students, student_data.roll_no) is not None:
        raise HTTPException(status_code= status.HTTP_409_CONFLICT,
                            detail= "Student with this roll number already exists"
        )

    new_student = student_data.model_dump()

    if not add_student(students, new_student):
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail= "Could not save student")

    return new_student


@app.get("/students", response_model= List[StudentResponse])
def get_all_students():
    students = load_students()
    return students

@app.get("/students/{roll_no}", response_model= StudentResponse)
def get_a_student(roll_no: int):

    students = load_students()
    student = get_student(students, roll_no)

    if student is None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                            detail= "Student not found")

    return student


@app.put("/students/{roll_no}", response_model= StudentResponse)
def update_a_student(roll_no: int, updated_data: StudentUpdate):

    students = load_students()

    if get_student(students, roll_no) is None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                            detail= "Student not found")

    success = update_student(students, roll_no, updated_data.model_dump())

    if not success:
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail= "Could not save student")

    return get_student(students, roll_no)


@app.delete("/students/{roll_no}")
def delete_a_student(roll_no: int):

    students = load_students()

    if get_student(students, roll_no) is None:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                                detail= "Student not found")

    success = delete_student(students, roll_no)

    if not success:
            raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                                detail= "Could not delete student")

    return {"message": "Student deleted successfully"}

