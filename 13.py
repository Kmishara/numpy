import numpy as np
l=[[10,20,30],[40,50,60]]
a=np.array(l)
print(l)
print(a)
b=a.flatten()
print(a)
print(b)
a[0][0]=100
print(a)
print(b)