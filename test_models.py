from models import StudentCreate

student = StudentCreate(
    name="Rahul",
    roll_no=101,
    marks={
        "Mathematics": 85,
        "Physics": 111,
        "Chemistry": 78
    }
)

print(student)
print(student.model_dump())