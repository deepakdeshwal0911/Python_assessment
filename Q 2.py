"""
Q2. Develop a grading system where marks of five subjects are entered by the user. The program should
calculate percentage, assign grades using nested if-else conditions, and identify whether the student qualifies for
a scholarship.
"""
def calculate_grade(marks):
    total_marks = sum(marks)
    percentage = (total_marks / 500) * 100

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 80:
        grade = 'B'
    elif percentage >= 70:
        grade = 'C'
    elif percentage >= 60:
        grade = 'D'
    else:
        grade = 'F'

    scholarship_eligibility = "Yes" if percentage >= 85 else "No"

    print(f"Total Marks: {total_marks}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print(f"Scholarship Eligibility: {scholarship_eligibility}")    


# Get marks for five subjects from the user
marks = []  
for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)
calculate_grade(marks)  

"""
Output:
Enter marks for subject 1: 85
Enter marks for subject 2: 90
Enter marks for subject 3: 78
Enter marks for subject 4: 92
Enter marks for subject 5: 88
Total Marks: 433.0              
Percentage: 86.60%
Grade: A
Scholarship Eligibility: Yes
"""