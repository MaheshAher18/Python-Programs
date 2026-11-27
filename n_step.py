import numpy as np
P = np.array([[0.7, 0.3],
[0.4, 0.6]])
n = int(input("Enter number of steps: "))
result = np.linalg.matrix_power(P, n)
print("\nTransition Probability Matrix:") 
print(P)
print("\n", n, "-Step Transition Probability Matrix:") 
print(result)