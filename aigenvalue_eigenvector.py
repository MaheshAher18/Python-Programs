import numpy as np

A = np.array([[4, 1],
              [2, 3]])

values, vectors = np.linalg.eig(A)

print("Eigenvalues:")
print(values)

print("Eigenvectors:")
print(vectors)

P = vectors
D = np.diag(values)

print("Diagonal Matrix:")
print(D)

print("P inverse A P:")
print(np.linalg.inv(P) @ A @ P) 