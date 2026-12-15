"""Program 16: Bar chart text annotations.
Dataset note: place any required input dataset file in this folder.
"""
import matplotlib.pyplot as plt
color=['red','black','green','yellow','blue']
likes=[50,80,30,60,70]
f, ax = plt.subplots()
ax.bar(color,likes,color=color)
ax.annotate(50, xy=(0.1, 50),  xytext=(0.3, 51.5),
arrowprops=dict(facecolor='cyan', shrink=0.05,connectionstyle="angle3"))
ax.annotate(80, xy=(1, 80),  xytext=(1.2, 80.5),
arrowprops=dict(facecolor='cyan', shrink=0.1))
ax.annotate(30, xy=(2, 30),  xytext=(2.2, 30.5),
arrowprops=dict(facecolor='cyan', shrink=0.1))
ax.annotate(60, xy=(3, 60),  xytext=(3.2, 60.5),
arrowprops=dict(facecolor='cyan', shrink=0.1))
ax.annotate(70, xy=(4, 70),  xytext=(4.2, 70.5),
arrowprops=dict(facecolor='cyan', shrink=0.1))
plt.title("Color Likes Count")
plt.xlabel("Colors")
plt.ylabel("Likes")
plt.show()
