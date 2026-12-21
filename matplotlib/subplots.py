import matplotlib.pyplot as plt


import matplotlib.pyplot as plt


#bar chart
categories=["Mon","Tue","Wed","Thurs","Fri"]
sales=[20,30,35,45,55]

#scatter chart
y1=[10,20,25,35,45]
y2=[20,30,35,45,55]

plt.figure(figsize=(10,6))

plt.subplot(1,2,1)# row,column , position
plt.bar(categories,sales)
plt.title("Weekly sales")
plt.xlabel("Week Days")
plt.ylabel("Daily Sales")


plt.subplot(1,2,2)# row,column , position
plt.scatter(y1,y2)
plt.title("Users Example")
plt.xlabel("User1")
plt.ylabel("User2")


plt.show()