import numpy as np
a1=np.array([[1,2],[3,4]])
a2=np.array([[5,6],[7,8]])
res=np.concatenate((a1,a2))
print(res)
res1=np.concatenate((a1,a2),axis=0)
print(res1)
res2=np.concatenate((a1,a2),axis=1)
print(res2)