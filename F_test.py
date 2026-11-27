import math
sample1 = [10, 12, 14, 16, 18]
sample2 = [8, 9, 10, 11, 12]
n1 = len(sample1) 
n2 = len(sample2)
mean1 = sum(sample1) / n1 
mean2 =sum(sample2)/ n2
var1 = sum((x - mean1) ** 2 for x in sample1) / (n1 - 1) 
var2 =sum((x - mean2) ** 2 for x in sample2) / (n2 - 1)
if var1 >= var2:
	F = var1 / var2 
	df1 = n1 - 1
	df2 = n2 - 1
else:
	F = var2 / var1 
	df1 = n2 - 1
	df2 = n1 - 1 
print("Sample 1 Variance:", var1) 
print("Sample 2 Variance:", var2) 
print("F-statistic:", round(F, 4))
print("Degrees of Freedom:", df1, "and", df2)
critical_value = 6.388
print("Critical F-value at 5% significance:", critical_value)
if F > critical_value:
	print("Rejectthe null hypothesis") 
else:
	print("Fail to reject the null hypothesis")