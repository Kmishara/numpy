import numpy as np
l=[[1,7,5],[18,420,33],[16,142,45]]
a=np.array(l)
print(a.min())
print(a.max())
print(a.sum())
print(a.mean())
print(a.std())
print(a.min(axis=0))
print(a.min(axis=1))
print(a.max(axis=0))
print(a.max(axis=1))