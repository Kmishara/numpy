import time
import numpy as np
l=[i for i in range(1000)]
start_time=time.perf_counter()
res=l*3
end_time=time.perf_counter()
print("list: ",end_time-start_time)

a=np.array(l)
start_time=time.perf_counter()
res1=a*3
end_time=time.perf_counter()
print("nparr: ",end_time-start_time)