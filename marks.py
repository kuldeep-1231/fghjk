SUBJECTS = ["Mathematics", "Chemistry", "Physics"]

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

get_all_marks()