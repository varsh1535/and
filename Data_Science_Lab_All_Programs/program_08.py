"""Program 8: Student performance: skewness by subject.
Dataset note: place any required input dataset file in this folder.
"""
import pandas as pd
import matplotlib.pyplot as plt

data =pd.read_csv("StudentsPerformance.csv")
print(data)
print("Skew of Cloud Computing score:", round(data['Cloud Computing'].skew(), 2))
print("Skew of Data Science:", round(data['Data Science'].skew(), 2))
print("Skew of Computer Networks:", round(data['Computer Network'].skew(), 2))

plt.subplot(1, 3, 1)
plt.hist(data['Cloud Computing'])
plt.title('Cloud Computing ')

plt.subplot(1, 3, 2)
plt.hist(data['Data Science'])
plt.title('Data Science ')

plt.subplot(1,3,3)
plt.hist(data['Computer Network'])
plt.title('Computer Network ')

plt.show()
