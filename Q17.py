"""Q17. Create a program that checks whether numbers entered by the user are Armstrong numbers using loops
and conditional statements."""
def is_armstrong_number(num):
    num_str = str(num)
    num_digits = len(num_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    return armstrong_sum == num
# Get user input
number = int(input("Enter a number to check if it's an Armstrong number: "))
# Check if the number is an Armstrong number
if is_armstrong_number(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")

"""Output:
Enter a number to check if it's an Armstrong number: 153
153 is an Armstrong number.
Enter a number to check if it's an Armstrong number: 123
123 is not an Armstrong number.
"""
