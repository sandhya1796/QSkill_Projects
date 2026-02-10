import numpy as np

def divide_matrices(A, B):
    if np.any(B == 0):
        return "Division not possible (division by zero)"
    return A / B
