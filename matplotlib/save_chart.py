import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Month":["Jan","Feb","Mar","Apr"],
    "Sales": [12000,11000,13000,25000]
}


df= pd.DataFrame(data)
print(df)

plt.bar(df["Month"],df["Sales"])

plt.title("Matplotlib with pandas")

plt.xlabel("Month")
plt.ylabel("sales")

plt.savefig("Monthly_sales.png")

plt.show()


