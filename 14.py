import numpy as np
l=[[99,88,77],[66,55,44]]
a=np.array(l)
print(l)
print(a)
b=a.ravel()
print(a)
print(b)
a[0][1]=800
print(a)
print(b) 