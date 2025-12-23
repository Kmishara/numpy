import numpy as np
l=[[10,11,12],[13,14,15]]
a=np.array(l)
print(l)
print(a)
print(a.shape)
b=a.reshape(3,2)
print(b)

# c=a.reshape(3,3)
# print(c)

d=np.resize(a,(3,3))
print(d)
e=np.resize(a,(4,3))
print(e)
f=np.resize(a,(2,2))
print(f)