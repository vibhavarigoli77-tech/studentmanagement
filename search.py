from data import students

def search_student():
    name = input("Enter Name: ")

    if name in students:
        print("Student Found")
    else:
        print("Student Not Found")