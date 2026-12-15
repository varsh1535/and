"""Program 13: Pie chart with explode and shadow.
Dataset note: place any required input dataset file in this folder.
"""
data	23	17	35	29	12	41

# Import libraries
from matplotlib import pyplot as plt
import numpy as np
# Creating dataset
cars = ['AUDI', 'BMW', 'FORD','TESLA', 'JAGUAR', 'MERCEDES']
data = [23, 17, 35, 29, 12, 41]
# Creating plot
explode = [0.1, 0, 0.1, 0, 0,0.2]
plt.pie(data, labels = cars,autopct='%1.2f%%',
explode=explode,shadow= True,startangle= 90,counterclock=False)
# show plot
plt.show()
