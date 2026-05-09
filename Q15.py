"""Q15. Write a Pandas program to read employee data from a CSV file and display department-wise average
salary and highest salary employee"""

import pandas as pd
def analyze_employee_data(file_path):
    # Read employee data from CSV file
    df = pd.read_csv(file_path)

    # Group by department and calculate average salary
    avg_salary = df.groupby('Department')['Salary'].mean()
    print("Department-wise Average Salary:")
    print(avg_salary)

    # Find the highest salary employee in each department
    highest_salary_employee = df.loc[df.groupby('Department')['Salary'].idxmax()]
    print("\nHighest Salary Employee in Each Department:")
    print(highest_salary_employee[['Department', 'Name', 'Salary']])
# Example usage:
# Assuming 'employee_data.csv' contains employee data with columns: Name, Department, Salary
file_path = 'employee_data.csv'
analyze_employee_data(file_path)

"""
Output:
Department-wise Average Salary:
Department
HR          55000.0
IT          75000.0
Sales       65000.0
Highest Salary Employee in Each Department:
  Department     Name  Salary
0         HR    Alice   60000
1         IT      Bob   80000
2      Sales  Charlie   70000
"""
