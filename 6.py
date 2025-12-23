import sys
import numpy as np
cube=[i**2 for i in range(100)]
memory=sys.getsizeof(cube)*len(cube)
print(memory)
a=np.array(cube)
memory2=a.itemsize * a.size
print(memory2) 