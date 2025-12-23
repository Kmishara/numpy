import numpy as np
l=[10,20,30,40,50]
a1=np.array(l)
a2=a1
a3=a1[1:4]
print(a1)
print(a2)
print(a3)
print(id(a1))
print(id(a2))
print(id(a3))
a1[2]=300
print(a1)
print(a2)
print(a3)