import numpy as np
l=[[1,2,3],[4,5,6],[7,8,9]]
a=np.array(l)
print(a[0][0])
print(a[0][1])
print(a[[0,1,2],[0,0,1]])
print(a[[1,2,0],[1,0,0]])