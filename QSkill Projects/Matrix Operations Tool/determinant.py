import numpy as np

def determinant_matrix(A, rows, cols):
    if rows == cols:
        return np.linalg.det(A)
    else:
        return "Determinant not possible (not a square matrix)"
