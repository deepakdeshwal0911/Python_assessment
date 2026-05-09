"""Q24. Create a function for division of two numbers and use exception handling to validate inputs and avoid
runtime errors.
"""
def safe_division(num1, num2):
    try:
        result = num1 / num2
        return f"The result of dividing {num1} by {num2} is: {result}"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except TypeError:
        return "Error: Both inputs must be numbers."
# Example usage
print(safe_division(10, 2))  # Valid division          
print(safe_division(10, 0))  # Division by zero error
print(safe_division(10, 'a'))  # Invalid input type error

"""Output:
The result of dividing 10 by 2 is: 5.0
Error: Cannot divide by zero.
Error: Both inputs must be numbers.
"""


