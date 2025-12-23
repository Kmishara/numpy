import numpy as np
l=[[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]]
a=np.array(l)
print(l)
print(a)
print(l[0][1][2])
print(a[0])
print(a[0][1])
print(a[0][1][2])
for blocks in a:
    for rows in blocks:
        for data in rows:
            print(data,end=' ')
        print()
    print()