import numpy as np
l=[10,80,50,45,35,90,120,110,5,180]
a=np.array(l)
print(a[a>40])
print(a[a<40])
print(a[np.logical_and(a>40,a<110)])
print(a[(a>40)&(a<110)])