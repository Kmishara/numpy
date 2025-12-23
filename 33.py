import numpy as np
l1=[10,20,30]
l2=[40,50,60]
a1=np.array(l1)
a2=np.array(l2)
res=np.concatenate((a1,a2))
print(res)