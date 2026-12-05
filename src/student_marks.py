def display_marks(name, marks):
    print("Student Marks Details")
    print("Student Name:", name)
    print("Total Marks:", marks)

    if marks >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")


display_marks("Priya", 85)