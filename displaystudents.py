import json
import addstudent 


def display():
    print("Displaying students...")

    with open("students.json", "r") as file:
        students_data = json.load(file)
    for student in students_data:
        print(f"Name: {student['name']}, Roll: {student['roll']}, Grade: {student['grade']}")