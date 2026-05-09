"""Q28. Develop a menu-driven mathematical utility program using functions for factorial, prime checking, and
Armstrong number checking"""

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
def is_prime(n):
    if n <= 1:
        return f"{n} is not a prime number."
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return f"{n} is not a prime number."
    return f"{n} is a prime number."
def is_armstrong(n):
    num_str = str(n)
    num_digits = len(num_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    if armstrong_sum == n:
        return f"{n} is an Armstrong number."
    else:
        return f"{n} is not an Armstrong number."
def menu():
    while True:
        print("\nMathematical Utility Program")
        print("1. Factorial")
        print("2. Prime Checking")
        print("3. Armstrong Number Checking")
        print("4. Exit")

        choice = input("Enter your choice (1/2/3/4): ")

        if choice == '1':
            num = int(input("Enter a number to find its factorial: "))
            print(f"Factorial of {num} is: {factorial(num)}")
        elif choice == '2':
            num = int(input("Enter a number to check if it's prime: "))
            print(is_prime(num))
        elif choice == '3':
            num = int(input("Enter a number to check if it's an Armstrong number: "))
            print(is_armstrong(num))
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")
# Call the menu function to start the program
menu()
"""Output:
Mathematical Utility Program
1. Factorial
2. Prime Checking
3. Armstrong Number Checking
4. Exit
Enter your choice (1/2/3/4): 1
Enter a number to find its factorial: 5
Factorial of 5 is: 120
Mathematical Utility Program
1. Factorial
2. Prime Checking
3. Armstrong Number Checking
4. Exit
Enter your choice (1/2/3/4): 2
Enter a number to check if it's prime: 7
7 is a prime number.
Mathematical Utility Program
1. Factorial
2. Prime Checking
3. Armstrong Number Checking
4. Exit
Enter your choice (1/2/3/4): 3
Enter a number to check if it's an Armstrong number: 153
153 is an Armstrong number.
Mathematical Utility Program
1. Factorial
2. Prime Checking
3. Armstrong Number Checking
4. Exit

Enter your choice (1/2/3/4): 4
Exiting the program. Goodbye!
"""
