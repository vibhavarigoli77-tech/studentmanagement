from add import add_student
from view import view_students
from search import search_student
from delete import delete_student

while True:
    print("\n1.Add")
    print("2.View")
    print("3.Search")
    print("4.Delete")
    print("5.Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Bye")
        break

    else:
        print("Invalid Choice")