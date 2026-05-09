"""Q7. Create a program that stores employee records in tuples. Each tuple should contain employee ID, name,
and salary. Display employees whose salary is above the average salary"""

# Employee records stored in tuples
employee_records = [    (1, "Alice", 50000),
    (2, "Bob", 60000),
    (3, "Charlie", 70000),
    (4, "David", 80000),
    (5, "Eve", 90000)
]

# Calculate the average salary
total_salary = sum(record[2] for record in employee_records)
average_salary = total_salary / len(employee_records)

# Display employees whose salary is above the average
print("Employees with salary above average:")
for emp_id, name, salary in employee_records:
    if salary > average_salary:
        print(f"ID: {emp_id}, Name: {name}, Salary: {salary}")

print(f"Average Salary: {average_salary}")

"""Output:
Employees with salary above average:
ID: 3, Name: Charlie, Salary: 70000
ID: 4, Name: David, Salary: 80000
ID: 5, Name: Eve, Salary: 90000
Average Salary: 70000.0
"""