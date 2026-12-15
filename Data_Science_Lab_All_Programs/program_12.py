"""Program 12: Compare two students using a bar graph.
Dataset note: place any required input dataset file in this folder.
"""
import matplotlib.pyplot as plt
import numpy as np
Stud1=[85,87,80,84,96]
Stud2=[65,64,55,54,60]
# create plot
X = np.arange(5)
width = 0.35
 plt.bar(X, Stud1, width, color='b',label='Student1')
# The bar of second plot starts where the first bar ends
plt.bar(X + width, Stud2, width,color='g',label='Student2')
plt.xlabel('Subject')
plt.ylabel('Scores')
plt.title('Student1 and Student2 Comparison ')
plt.xticks(X + width/2, ['CC', 'DS', 'CN', 'ENG', 'FE'])
plt.legend()
plt.show()
