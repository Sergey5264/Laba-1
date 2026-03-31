import numpy as np
import time

def slow_multiplication(size):
    print(f"Starting slow multiplication (size {size})...")
    a = [[1.1] * size for _ in range(size)]
    b = [[2.2] * size for _ in range(size)]
    c = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            for k in range(size):
                c[i][j] += a[i][k] * b[k][j]

def fast_multiplication(size):
    print(f"Starting fast NumPy multiplication (size {size})...")
    a = np.full((size, size), 1.1)
    b = np.full((size, size), 2.2)
    c = np.dot(a, b)

if __name__ == "__main__":
    slow_multiplication(300)
    fast_multiplication(2000)