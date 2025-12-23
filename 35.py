import numpy as np
a1=np.array([[1,2],[3,4]])
a2=np.array([[5,6],[7,8]])
res=np.vstack((a1,a2))
print(res)
res1=np.hstack((a1,a2))
print(res1)