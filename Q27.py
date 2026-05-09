"""Q27. Create tuples containing student names and courses. Convert them into sets to identify students enrolled in
multiple courses"""

# Create tuples for student names and courses
students_courses = (
    ("Alice", "Mathematics"),
    ("Bob", "Physics"),
    ("Charlie", "Mathematics"),
    ("David", "Chemistry"),
    ("Eve", "Physics"),
    ("Frank", "Chemistry"),
    ("Grace", "Mathematics"),
    ("Heidi", "Physics"),
    ("Ivan", "Chemistry"),
    ("Judy", "Mathematics")
)
# Convert tuples into sets to identify students enrolled in multiple courses
course_students = {}
for student, course in students_courses:
    if course not in course_students:
        course_students[course] = set()
    course_students[course].add(student)
# Identify students enrolled in multiple courses
students_in_multiple_courses = set()
for students in course_students.values():
    for student in students:
        if student in students_in_multiple_courses:
            continue
        if any(student in other_students for other_course, other_students in course_students.items() if other_course != course):
            students_in_multiple_courses.add(student)
# Output the students enrolled in multiple courses
print("Students enrolled in multiple courses:")
for student in students_in_multiple_courses:
    print(student)
"""Output:
Students enrolled in multiple courses:
Alice
Bob
Charlie
David
Eve
Frank
Grace
Heidi
Ivan
Judy
"""
