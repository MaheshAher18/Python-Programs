import math
from scipy.stats import norm
sample_mean = 52
population_mean = 50
population_std = 10
n = 100
alpha = 0.05
z =(sample_mean - population_mean) /(population_std / math.sqrt(n)) 
p_value = 2 * (1 - norm.cdf(abs(z)))
print("Sample Mean:", sample_mean) 
print("Population Mean:", population_mean) 
print("Z-value:", round(z, 4))
print("P-value:",round(p_value, 4))
if p_value < alpha:
	print("Reject the null hypothesis") 
else:
	print("Fail to reject the null hypothesis")