"""Program 11: Salary data: regression line.
Dataset note: place any required input dataset file in this folder.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# Read dataset
data = pd.read_csv("Salary_Data.csv")
# Select variables
x = data['YearsExperience']
y = data['Salary']
# Calculate correlation
print("Correlation Coefficient:", np.corrcoef(x, y)[0, 1])
# Calculate slope and intercept
m, b = np.polyfit(x, y, 1)
print("Slope:", round(m, 2))
print("Intercept:", round(b, 2))
# Plot scatter points and regression line
plt.scatter(x, y)
plt.plot(x, m*x + b, color='red', label='Regression Line')
# Add labels and title
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.title("Experience vs Salary")
plt.legend()
plt.show()
