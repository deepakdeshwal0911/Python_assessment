'''Q37. Write a recursive function to calculate the sum of digits of a given number and compare it with iterative
approach.
'''
def sum_of_digits_recursive(n):
    if n < 10:
        return n
    else:
        return (n % 10) + sum_of_digits_recursive(n // 10)
def sum_of_digits_iterative(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
# Example usage
number = 12345
recursive_sum = sum_of_digits_recursive(number)
iterative_sum = sum_of_digits_iterative(number)
print(f"Sum of digits (recursive) for {number}: {recursive_sum}")
print(f"Sum of digits (iterative) for {number}: {iterative_sum}")

"""
Output:
Sum of digits (recursive) for 12345: 15
Sum of digits (iterative) for 12345: 15
"""
