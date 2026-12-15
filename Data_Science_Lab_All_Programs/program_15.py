"""Program 15: Student performance: 2x2 subplot.
Dataset note: place any required input dataset file in this folder.
"""
Test	T1	T2	T3	T4	T5	T6
CC	20	23	25	26	28	30
DS	30	28	25	29	30	28
CN	29	28	25	22	21	19
ENG	15	19	20	15	22	23


import matplotlib.pyplot as plt

Test = ['T1', 'T2', 'T3', 'T4', 'T5', 'T6']

CC = [20, 23, 25, 26, 28, 30]
DS = [30, 28, 25, 29, 30, 28]
CN = [29, 28, 25, 22, 21, 19]
ENG = [15, 19, 20, 15, 22, 23]

fig, ax = plt.subplots(2, 2)

ax[0, 0].plot(Test, CC, 'r-.')
ax[0, 0].set_title('Cloud Computing')

ax[0, 1].plot(Test, DS, 'g--')
ax[0, 1].set_title('Data Science')

ax[1, 0].plot(Test, CN, 'y.-')
ax[1, 0].set_title('Computer Network')

ax[1, 1].plot(Test, ENG, 'b--')
ax[1, 1].set_title('English')

plt.tight_layout()
plt.show()
plt.show()
