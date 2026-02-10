import numpy as np
from addition import add_matrices
from subtraction import subtract_matrices
from multiplication import multiply_matrices
from division import divide_matrices
from transpose import transpose_matrix
from determinant import determinant_matrix

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter elements of Matrix A:")
A = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"A[{i}][{j}]: "))
        row.append(value)
    A.append(row)

print("Enter elements of Matrix B:")
B = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"B[{i}][{j}]: "))
        row.append(value)
    B.append(row)
    
A = np.array(A)
B = np.array(B)

print("\nMatrix A:")
print(A)

print("\nMatrix B:")
print(B)

print("\nAddition:")
print(add_matrices(A, B))

print("\nSubtraction:")
print(subtract_matrices(A, B))

print("\nMultiplication:")

if A.shape[1] == B.shape[0]:
    result = multiply_matrices(A, B)
    print(result)
else:
    print("Matrix multiplication not possible (columns of A must equal rows of B)")
    
print("\nDivision (A / B):")
print(divide_matrices(A, B))    

print("\nTranspose of Matrix A:")
print(transpose_matrix(A))

print("\nDeterminant of Matrix A:")
print(determinant_matrix(A, rows, cols))
