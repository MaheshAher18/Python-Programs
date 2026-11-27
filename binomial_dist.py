import numpy as np
import matplotlib.pyplot as plt
import math
n = 10 
p = 0.5
x = np.arange(0, n + 1)
y = []
for r in x:
 probability = (math.factorial(n) /
 (math.factorial(r) * math.factorial(n-r))) * \
 (p ** r) * ((1-p) ** (n-r))
 y.append(probability)
plt.bar(x, y)
plt.title("Binomial Distribution")
plt.xlabel("Number of Successes")
plt.ylabel("Probability")
plt.show()
mean = 50
std = 10
x = np.linspace(10, 90, 100)
y = (1 / (std * np.sqrt(2 * np.pi))) * \
 np.exp(-((x - mean) ** 2) / (2 * std ** 2))
plt.plot(x, y)
plt.title("Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Probability Density")
plt.show()