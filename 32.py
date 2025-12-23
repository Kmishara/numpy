import numpy as np
l=[10,20,30,40,50,60]
a=np.array(l)
np.savetxt("data1",a)
print("Array is stored in txt file")
res1=np.loadtxt("data1")
print(res1)