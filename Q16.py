"""Q16. Write a Python program using functions and loops to generate Fibonacci numbers up to N and store only
even Fibonacci numbers in a list."""

def generate_fibonacci(n):
    fib_sequence = []
    a, b = 0, 1
    while a <= n:
        fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence
def filter_even_fibonacci(fib_sequence):
    even_fib = [num for num in fib_sequence if num % 2 == 0]
    return even_fib
# Get user input for N
N = int(input("Enter a number N to generate Fibonacci numbers up to: "))
# Generate Fibonacci numbers up to N
fibonacci_numbers = generate_fibonacci(N)
# Filter even Fibonacci numbers
even_fibonacci_numbers = filter_even_fibonacci(fibonacci_numbers)
# Display the even Fibonacci numbers
print("Even Fibonacci numbers up to", N, ":", even_fibonacci_numbers)


"""Output:
Enter a number N to generate Fibonacci numbers up to: 30
Even Fibonacci numbers up to 30 : [0, 2, 8, 34]
"""
    