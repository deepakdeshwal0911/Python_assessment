"""Q23. Create a simple calculator program that performs basic arithmetic operations (addition, subtraction, multiplication, division) with error handling for invalid inputs."""

def calculator():
    print("Simple Calculator")
    print("Select operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter choice (1/2/3/4): ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Invalid input. Please enter numeric values.")
        return

    if choice == '1':
        result = num1 + num2
        operation = "Addition"
    elif choice == '2':
        result = num1 - num2
        operation = "Subtraction"
    elif choice == '3':
        result = num1 * num2
        operation = "Multiplication"
    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
            operation = "Division"
        else:
            print("Error: Division by zero is not allowed.")
            return
    else:
        print("Invalid input")
        return

    print(f"{operation} of {num1} and {num2} is: {result}")
# Call the calculator function
calculator()
"""Output:
Simple Calculator
Select operation:
1. Addition
2. Subtraction
3. Multiplication
4. Division
Enter choice (1/2/3/4): 1
Enter first number: 10
Enter second number: 5
Addition of 10.0 and 5.0 is: 15.0
"""
