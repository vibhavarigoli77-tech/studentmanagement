from data import students

def delete_student():
    name = input("Enter Name: ")

    if name in students:
        students.remove(name)
        print("Student Deleted")
    else:
        print("Student Not Found")