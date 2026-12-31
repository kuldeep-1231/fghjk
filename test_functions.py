import functions
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as temp_dir:

    # Use a temporary JSON file instead of your real students.json
    functions.DATA_FILE = Path(temp_dir) / "test_students.json"

    students = functions.load_students()

    student1 = {
        "name": "Rahul",
        "roll_no": 101,
        "marks": {
            "Mathematics": 80,
            "Chemistry": 90,
            "Physics": 70
        }
    }

    student2 = {
        "name": "Amit",
        "roll_no": 102,
        "marks": {
            "Mathematics": 60,
            "Chemistry": 70,
            "Physics": 80
        }
    }

    # Test add_student()
    assert functions.add_student(students, student1) == True
    assert functions.add_student(students, student2) == True

    # Test duplicate roll number
    assert functions.add_student(students, student1) == False

    # Test get_student()
    assert functions.get_student(students, 101)["name"] == "Rahul"
    assert functions.get_student(students, 999) is None

    # Test update_student()
    updated_data = {
        "name": "Rahul Sharma",
        "marks": {
            "Mathematics": 90,
            "Chemistry": 90,
            "Physics": 90
        }
    }

    assert functions.update_student(students, 101, updated_data) == True
    assert functions.get_student(students, 101)["name"] == "Rahul Sharma"

    # Test calculations
    assert functions.calculate_total(students[0]) == 270
    assert functions.calculate_percentage(students[0]) == 90
    assert functions.calculate_result(students[0]) == "Pass"

    # Test topper
    toppers = functions.get_topper(students)
    assert toppers[0]["roll_no"] == 101

    # Test delete_student()
    assert functions.delete_student(students, 102) == True
    assert functions.get_student(students, 102) is None

    # Test deleting a non-existent student
    assert functions.delete_student(students, 999) == False

    print("All tests passed!")