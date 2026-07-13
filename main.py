import college

college.welcome()

# List
students = [
    "Ali",
    "Ahmed",
    "Sara",
    "Ayesha",
    "Fatima"
]

college.display_students(students)

students.append("Haseeb")

students.remove("Ahmed")

students[1] = "Zainab"

print("\nUpdated Student List:")
college.display_students(students)

print("\nTotal Students:", college.total_students(students))


# Tuple
student_info = (
    101,
    "Computer Science",
    "5th Semester"
)

print("\nStudent Information")

print("Roll Number:", student_info[0])
print("Department:", student_info[1])
print("Semester:", student_info[2])

# The comment line below gives an error.
# student_info[0] = 102

print("\nExplanation:")
print("Tuples cannot be modified because they are immutable.")

# Sets
clubs = {
    "Sports",
    "Drama",
    "Sports",
    "Debate",
    "Cricket",
    "Drama"
}

print("\nClub Names:")
print(clubs)

clubs.add("Science")

clubs.remove("Drama")

if "Sports" in clubs:
    print("\nSports club is available.")
else:
    print("\nSports club is not available.")

print("\nUpdated Club Names:")
print(clubs)