import addstudent as Addstudentt
import displaystudents as Displaystudentt
import updatestudent as Updatestudentt
import deletestudent as Deletestudentt
while True:
    print("Choose an option:")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    option = int(input())

    if option == 1:
        
        Addstudentt.add_student()


    elif option == 2:
       
        Displaystudentt.display()

    elif option == 3:
        Updatestudentt.update_student()
    elif option == 4:
        Deletestudentt.delete_student()
    elif option == 5:
        print("Exiting...")
        break        

