"""Q12. Develop a calculator program that handles division by zero, invalid inputs, and incorrect operations using
multiple exception blocks."""
def calculator():
    print("Simple Calculator")
    print("Select operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    try:
        choice = input("Enter choice (1/2/3/4): ")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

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
                raise ZeroDivisionError("Division by zero is not allowed.")
        else:
            raise ValueError("Invalid input for operation choice.")
        
        print(f"{operation} of {num1} and {num2} is: {result}")

    except ValueError as ve:
        print(f"Value Error: {ve}")
    except ZeroDivisionError as zde:
        print(f"Zero Division Error: {zde}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
# Call the calculator function
calculator()    
"""Output:
Simple Calculator   
Select operation:
1. Addition
2. Subtraction
3. Multiplication
4. Division
Enter choice (1/2/3/4): 4
Enter first number: 10
Enter second number: 0
Zero Division Error: Division by zero is not allowed.
"""
