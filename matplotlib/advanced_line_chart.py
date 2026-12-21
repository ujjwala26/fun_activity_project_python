import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y1=[10,20,25,35,45]

y2=[20,30,40,50,60]

plt.plot(x,y1, label ="Sales 2024")
plt.plot(x,y2,label="Sales 2025")



plt.title("yoy sales ")
plt.xlabel("Months")
plt.ylabel("sales")

plt.legend()

plt.show()