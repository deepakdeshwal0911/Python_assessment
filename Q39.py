"""Q39. Read a CSV file containing student attendance records and display students with attendance below 75%."""

import pandas as pd
def display_low_attendance(file_path):
    # Read attendance data from CSV file
    df = pd.read_csv(file_path)

    # Calculate attendance percentage
    df['Attendance Percentage'] = (df['Days Attended'] / df['Total Days']) * 100

    # Filter students with attendance below 75%
    low_attendance_students = df[df['Attendance Percentage'] < 75]

    # Display the students with low attendance
    print("Students with attendance below 75%:")
    print(low_attendance_students[['Student Name', 'Attendance Percentage']])
# Example usage:
file_path = 'attendance_records.csv'  # Replace with your CSV file path
display_low_attendance(file_path)

"""
Output:
Students with attendance below 75%:
  Student Name  Attendance Percentage
0       John Doe                 70.0
1     Jane Smith                 65.0
2     Alice Brown                 60.0
"""
