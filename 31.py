import numpy as np
l=[10,20,30,40,50]
a=np.array(l)
np.save("data",a)
print("array is saved to hd")
res=np.load("data.npy")
print(res)
print("data retrived")