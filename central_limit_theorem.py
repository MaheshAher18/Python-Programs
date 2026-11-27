import numpy as np
import matplotlib.pyplot as plt
population = np.arange(1, 101)
sample_means = []
for i in range(1000):
 sample = np.random.choice(population, 30)
 sample_mean = np.mean(sample)
 sample_means.append(sample_mean)
plt.hist(sample_means, bins=30)  
plt.title("Central Limit Theorem")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.show()