"""Program 9: Student performance: describe and distribution.
Dataset note: place any required input dataset file in this folder.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm
import openpyxl
data =pd.read_csv("StudentsPerformance.csv")
print(data)
print(data['Data Science'].describe())
print("Skewness =", round(data['Data Science'].skew(), 2))
sns.distplot(data['Data Science'], fit=norm, color="r")
plt.show()
