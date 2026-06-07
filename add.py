from data import students

def add_student():
    name = input("Enter Name: ")
    students.append(name)
    print("Student Added!")