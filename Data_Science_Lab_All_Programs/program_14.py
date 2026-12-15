"""Program 14: Student marks: percentage colour bar.
Dataset note: place any required input dataset file in this folder.
"""
marks= [30,28,22,18,15,5,0,19,22,23]
import matplotlib.pyplot as plt

students = ['Amita', 'Roopa', 'Sonali', 'Santosh', 'Manali',
            'Mohan', 'Paramveer', 'Hema', 'Gita', 'Sohan']

marks = [30, 28, 22, 18, 15, 5, 0, 19, 22, 23]

percentage = [i / 30 * 100 for i in marks]

p = plt.scatter(students, marks, c=percentage, cmap='cool')

plt.colorbar(p, label='Percentage',orientation="horizontal")
plt.title('Student Performance in DS Subject')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.xticks(fontsize=8,rotation=15)
plt.show()
