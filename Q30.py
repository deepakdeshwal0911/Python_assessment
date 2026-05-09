'''Q30. Write a NumPy program to create two matrices and perform addition, subtraction, multiplication, and
inverse operations.'''
import numpy as np
# Create two matrices
matrix_a = np.array([[1, 2], [3, 4]])
matrix_b = np.array([[5, 6], [7, 8]])
# Perform addition
addition_result = matrix_a + matrix_b
# Perform subtraction
subtraction_result = matrix_a - matrix_b
# Perform multiplication
multiplication_result = np.dot(matrix_a, matrix_b)
# Perform inverse operation (only for square matrices)
try:
    inverse_a = np.linalg.inv(matrix_a)
except np.linalg.LinAlgError:
    inverse_a = "Matrix A is singular and cannot be inverted."
try:    inverse_b = np.linalg.inv(matrix_b)
except np.linalg.LinAlgError:
    inverse_b = "Matrix B is singular and cannot be inverted."  
# Display results
print("Matrix A:\n", matrix_a)
print("Matrix B:\n", matrix_b)
print("Addition of A and B:\n", addition_result)
print("Subtraction of A and B:\n", subtraction_result)
print("Multiplication of A and B:\n", multiplication_result)
print("Inverse of Matrix A:\n", inverse_a)
print("Inverse of Matrix B:\n", inverse_b)
'''Output:
Matrix A:
 [[1 2]
 [3 4]]
Matrix B:
 [[5 6]
 [7 8]] 
Addition of A and B:
 [[ 6  8]
 [10 12]]
Subtraction of A and B:
 [[-4 -4]
 [-4 -4]]
Multiplication of A and B:
 [[19 22]
 [43 50]]
Inverse of Matrix A:
 [[-2.   1. ]
 [ 1.5 -0.5]]
Inverse of Matrix B:
 [[-4.   3. ]
 [ 3.5 -2.5]]
'''
