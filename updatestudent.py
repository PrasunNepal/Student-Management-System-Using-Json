import json
import student as Studentt
import addstudent

def update_student():
    print("Enter the roll number of the student to update:")    
    roll = int(input())

    with open("students.json", "r") as file:
        students_data = json.load(file)
        if students_data:
            for student in students_data:
                if student['roll'] == roll:
                    print(f"Current Name: {student['name']}, Current Grade: {student['grade']}")
                    print("Enter the new name of the student:")
                    new_name = input()
                    print("Enter the new grade of the student:")
                    new_grade = int(input())
                    
                    student['name'] = new_name
                    student['grade'] = new_grade
                    
                    with open("students.json", "w") as file:
                        json.dump(students_data, file)
                    
                    print(f"Student with roll number {roll} updated successfully!")
                    return
            print(f"No student found with roll number {roll}.")