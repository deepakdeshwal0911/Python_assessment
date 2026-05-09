"""
Q19. Write a function that accepts a list of integers and returns a new list containing factorial of only even
numbers.
"""
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
def factorial_of_even_numbers(numbers):
    even_factorials = [factorial(num) for num in numbers if num % 2 == 0]
    return even_factorials
# Example usage
input_numbers = [1, 2, 3, 4, 5, 6]
result = factorial_of_even_numbers(input_numbers)
print("Factorials of even numbers:", result)
"""Output:
Factorials of even numbers: [2, 24, 720]
"""
