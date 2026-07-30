import json

def delete_student():
    print("Enter the roll number of student to delete:")
    roll = int(input())

    with open("students.json", "r") as file:
        students_data = json.load(file)
    for student in students_data:
        if student['roll'] == roll:
            students_data.remove(student)
            with open("students.json", "w") as file:
                json.dump(students_data, file)
            print(f"Student with roll number {roll} deleted successfully!")
            return
    print(f"No student found with roll number {roll}.")