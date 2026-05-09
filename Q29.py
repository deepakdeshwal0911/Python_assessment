"""Q29. Create a DataFrame containing student marks in multiple subjects. Calculate total marks, percentage, and
assign grades using apply() function.
"""
import pandas as pd
# Create a DataFrame with student marks
data = {
    'Student': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Math': [85, 78, 92, 88, 90],
    'Physics': [80, 82, 95, 90, 85],
    'Chemistry': [78, 85, 88, 92, 80]
}
df = pd.DataFrame(data)
# Function to calculate total marks, percentage, and assign grades
def calculate_results(row):
    total_marks = row['Math'] + row['Physics'] + row['Chemistry']
    percentage = (total_marks / 300) * 100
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
    return pd.Series([total_marks, percentage, grade], index=['Total Marks', 'Percentage', 'Grade'])
# Apply the function to the DataFrame
df[['Total Marks', 'Percentage', 'Grade']] = df.apply(calculate_results, axis=1)
# Display the updated DataFrame
print(df)
"""Output:
   Student  Math  Physics  Chemistry  Total Marks  Percentage Grade
0    Alice    85       80         78          243   81.000000     B
1      Bob    78       82         85          245   81.
333333     B
2  Charlie    92       95         88          275   91.
333333     A
3    David    88       90         92          270   90.000000     A
4      Eve    90       85         80          255   85.000000     B

"""