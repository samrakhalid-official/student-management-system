def welcome():
    print("_______________________________________")
    print("\nWelcome to Student Management System")
    print("_______________________________________")


def display_students(student_list):
    print("\nStudent List:")
    for student in student_list:
        print(student)


def total_students(student_list):
    return len(student_list)