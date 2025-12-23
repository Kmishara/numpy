import numpy as np
emp_details=[(102,25,15000),
             (98,28,25000),
             (90,22,10000)
             ]
user_def_dtype=[("emp_id",int),
                ("emp_age",int),
                ("emp_sal",int)
                ]
a=np.array(emp_details,dtype=user_def_dtype)
print(a)
print("before sorting")
for data in a:
    print(data)
a2=np.sort(a,order='emp_id')
print("after sorting")
for data in a2:
    print(data)
a3=np.sort(a,order="emp_age")
for data in a3:
    print(data)