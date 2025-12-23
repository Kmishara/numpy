import numpy as np
l=[[1,2,3],[4,5,6]]
a=np.array(l)
print(l)
print(a)
print(a.shape)
print(a[0])
print(a[1][2])
for rows in a:
    for data in rows:
        print(data,end=' ')
    print()
print(len(a))