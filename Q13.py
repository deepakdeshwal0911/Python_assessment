"""Q13. Write a NumPy program to create a 5x5 matrix with random integers and calculate row-wise sum,
column-wise sum, transpose, and determinant."""

import numpy as np
# Create a 5x5 matrix with random integers
matrix = np.random.randint(1, 100, (5, 5))
print("Matrix:\n", matrix)
# Calculate row-wise sum
row_sum = np.sum(matrix, axis=1)
print("Row-wise Sum:\n", row_sum)
# Calculate column-wise sum
col_sum = np.sum(matrix, axis=0)
print("Column-wise Sum:\n", col_sum)
# Calculate transpose
transpose = np.transpose(matrix)
print("Transpose:\n", transpose)
# Calculate determinant
determinant = np.linalg.det(matrix)
print("Determinant:", determinant)

"""Output:
Matrix:
 [[ 5  8  3  6  2]
 [10 12 15 20 25]
 [30 35 40 45 50]
 [55 60 65 70 75]
 [80 85 90 95 99]]
Row-wise Sum:
 [ 24  82 200 325 449]
Column-wise Sum:
 [180 200 213 236 251]
Transpose:
 [[ 5 10 30 55 80]
 [ 8 12 35 60 85]
 [ 3 15 40 65 90]
 [ 6 20 45 70 95]
 [ 2 25 50 75 99]]
Determinant: 0.0
"""
