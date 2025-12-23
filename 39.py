import numpy as np
l1=[[3,1],[1,2]]
l2=[[9],[8]]
a1=np.array(l1)
a2=np.array(l2)
res=np.linalg.solve(a1,a2)
print(res)