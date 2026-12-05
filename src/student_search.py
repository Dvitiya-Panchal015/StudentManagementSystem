students = [
    {"id": 1, "name": "Rahul", "course": "Data Science"},
    {"id": 2, "name": "Sunil", "course": "Python"},
    {"id": 3, "name": "Priya", "course": "Computer Science"}
]


def search_student(student_id):
    for student in students:
        if student["id"] == student_id:
            print("Student Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Course:", student["course"])
            return

    print("Student Not Found!")


search_student(2)