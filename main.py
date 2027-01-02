from typing import List
from fastapi import FastAPI, HTTPException, status
import functions
from models import StudentCreate, StudentResponse, StudentUpdate

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Student Marks Manager API is running"}

@app.post("/students", response_model = StudentResponse, status_code = status.HTTP_201_CREATED)
def create_student(student_data: StudentCreate):

    students = functions.load_students()

    if functions.get_student(students, student_data.roll_no) is not None:
        raise HTTPException(status_code= status.HTTP_409_CONFLICT,
                            detail= "Student with this roll number already exists"
        )

    new_student = student_data.model_dump()

    if not functions.add_student(students, new_student):
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail= "Could not save student")

    return functions.student_response(new_student)


@app.get("/students", response_model= List[StudentResponse])
def get_all_students():

    students = functions.load_students()

    students_data = []

    for student in students:
        students_data.append(functions.student_response(student))

    return students_data
    


@app.get("/students/toppers")
def show_toppers():
    students = functions.load_students()

    toppers = functions.get_topper(students)

    if not students:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                                detail= "No students exist")

    return [functions.student_response(student) for student in toppers]


@app.get("/students/{roll_no}", response_model= StudentResponse)
def get_a_student(roll_no: int):

    students = functions.load_students()
    student = functions.get_student(students, roll_no)

    if student is None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                            detail= "Student not found")

    return functions.student_response(student)


@app.put("/students/{roll_no}", response_model= StudentResponse)
def update_a_student(roll_no: int, updated_data: StudentUpdate):

    students = functions.load_students()

    if functions.get_student(students, roll_no) is None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                            detail= "Student not found")

    success = functions.update_student(students, roll_no, updated_data.model_dump())

    if not success:
        raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail= "Could not save student")

    return functions.student_response(functions.get_student(students, roll_no))


@app.delete("/students/{roll_no}")
def delete_a_student(roll_no: int):

    students = functions.load_students()

    if functions.get_student(students, roll_no) is None:
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                                detail= "Student not found")

    success = functions.delete_student(students, roll_no)

    if not success:
            raise HTTPException(status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
                                detail= "Could not delete student")

    return {"message": "Student deleted successfully"}
 