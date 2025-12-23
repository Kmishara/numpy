import numpy as np
l=[[99,88,77],[66,55,44]]
a=np.array(l)
print(a)
print(a.shape)
b=np.resize(a,(3,2))
print(b)
print(b.shape)