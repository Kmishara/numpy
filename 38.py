import numpy as np
a=12
b=14
print(np.binary_repr(a))
print(np.binary_repr(b))
print(np.bitwise_and(a,b))
l=[[1,2],[3,4]]
a1=np.array(l)
print(np.linalg.matrix_power(a1,2))
print(np.linalg.matrix_power(a1,3))
print(np.linalg.matrix_power(a1,0))
print(np.linalg.matrix_power(a1,-1))