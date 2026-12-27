def get_valid_roll_no():
    while True:
        try:
            roll_no = int(input("Enter roll number: ").strip())
            if roll_no > 0:
                return roll_no
            print("Roll number must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")
