"""Program 10: Regression line: chimpanzees and hunts.
Dataset note: place any required input dataset file in this folder.
"""
# Import packages
import numpy as np
import matplotlib.pyplot as plt
x = np.array([1, 2, 3, 4, 5, 6, 7, 8])
y = np.array([30, 45, 51, 57, 60, 65, 70, 71])
# Calculate slope and intercept
b, a = np.polyfit(x, y, 1)
print("Line Slope:", round(b, 4))
print("Line Intercept:", round(a, 4))
# Calculate predicted values
y_pred = b * x + a
# Draw scatter plot and regression line
plt.scatter(x, y, color='red')
plt.plot(x, y_pred, color='green', label='Regression Line')
plt.xlabel('Number of Chimpanzees')
plt.ylabel('Number of Hunts')
plt.title('Number of Chimpanzees Vs Number of Hunts')
plt.legend()
plt.show()
