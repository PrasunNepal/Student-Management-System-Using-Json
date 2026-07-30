import json
import student as Studentt 



def add_student(): 
    students_data = []
    

    

    print("Enter the roll number of the student:")
    roll = int(input())

    with open("students.json", "r") as file:
         students_data = json.load(file)
         if any(student['roll'] == roll for student in students_data):
             print(f"Student with roll number {roll} already exists.")
             return
         
    print("Enter the name of the student:")
    name = input()
         
    print("Enter the grade of the student:")
    grade = int(input())

    
    new_student = Studentt.student(name,roll,grade)
    student_data ={
        "name" : new_student.name,
        "roll" : new_student.roll, 
        "grade" : new_student.grade
     }
     

    
    students_data.append(student_data)
    
    print(f"Student {name} added successfully!")

    with open("students.json", "w") as file:
        json.dump(students_data, file)