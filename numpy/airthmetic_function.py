import numpy as np 

############## min & max functions #################

var = np.array([1,2,3,4,5])

print("min : ", var.min(),np.argmin(var))
print("max : ", var.max(),np.argmax(var))
