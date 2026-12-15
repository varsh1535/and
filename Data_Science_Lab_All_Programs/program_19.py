"""Program 19: Body fat dataset: correlation heatmap.
Dataset note: place any required input dataset file in this folder.
"""
import matplotlib.pyplot as plt
import pandas as pd
import openpyxl
import numpy as np

data=pd.read_csv("bodyfat.csv")
print(data)
corr=data.corr()
print(corr)
fig ,ax=plt.subplots()
plt.title("Body Fat Correlation")
im= ax.imshow(corr.values)
# set labels
ax.set_xticks(np.arange(len(corr.columns)))
ax.set_yticks(np.arange(len(corr.columns)))
ax.set_xticklabels(corr.columns)
ax.set_yticklabels(corr.columns)
#Adding values
for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):
        text = ax.text(j, i, np.around(corr.iloc[i, j], decimals=2),
ha="center", va="center", color="red")
plt.show()
