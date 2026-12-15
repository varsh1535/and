"""Program 4: Temperature dataset: monthly summary.
Dataset note: place any required input dataset file in this folder.
"""
import pandas as pd
import openpyxl
import numpy as np
data=pd.read_excel("belgavitemp2022.xlsx")
print(data)
df1 = (data.groupby(["Year", "Month"],sort=False).agg(Avg_of_Max_Temp=("Max", 'mean'),
Max_temp=("Max",'max'),Avg_of_Min_Temp=("Min", 'mean'),Min_temp=("Min",'min')))
print(df1)
