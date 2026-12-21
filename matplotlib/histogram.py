import matplotlib.pyplot as plt
import random 

data = [random.randint(1,10) for _ in range(100)]
plt.hist(data,bins=5)
plt.title("Histogram Example")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()