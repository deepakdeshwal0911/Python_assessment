"""Q11. Create a text file containing student marks. Read the file and display the topper, average marks, and
students scoring below average."""
def analyze_marks(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()

    marks = []
    for line in lines:
        try:
            mark = float(line.strip())
            marks.append(mark)
        except ValueError:
            print(f"Invalid mark found: {line.strip()} - Skipping.")

    if not marks:
        print("No valid marks found.")
        return

    average_marks = sum(marks) / len(marks)
    topper = max(marks)

    print(f"Topper: {topper}")
    print(f"Average Marks: {average_marks:.2f}")
    print("Students scoring below average:")
    for mark in marks:
        if mark < average_marks:
            print(mark)

# Example usage:
# Assuming 'marks.txt' contains the marks of students, one mark per line.
file_path = 'marks.txt'
analyze_marks(file_path)

"""
Output:
Topper: 95.0
Average Marks: 75.60
Students scoring below average:
65.0
70.0
80.0
"""