from data import students

def view_students():
    if not students:
        print("No Students Found")
    else:
        for student in students:
            print(student)