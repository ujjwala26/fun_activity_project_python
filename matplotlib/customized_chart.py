import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[10,20,25,35,45]


plt.plot(x,y)

plt.plot(x,y, color="green", linewidth=3, linestyle="--",markersize=12,marker="o" )
plt.title("Customized Chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.show()