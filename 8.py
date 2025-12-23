import numpy as np
l=[10,20,30]
a=np.array(l)
print("a: ",a)

l1=range(100)
a1=np.array(l1)
print("a1: ",a1)

a2=np.arange(100)
print("a2: ",a2)

a3=np.arange(10,40)
print("a3: ",a3)

a4=np.arange(0.1,0.6,0.1)
print("a4: ",a4)

a5=np.arange(10,40,5)
print("a5: ",a5)

a6=np.linspace(0.2,0.3)
print("a6: ",a6)

a7=np.linspace(0.2,0.5,5)
print("a7: ",a7)

a8=np.zeros(3)
print("a8: ",a8)

a9=np.ones(3)
print("a9: ",a9)

a10=np.zeros((3,3))
print("a10: ",a10)

a11=np.ones((3,3))
print("a11: ",a11)

a12=np.zeros((3,3),dtype=int)
print("a12: ",a12)

a13=np.ones((3,3),dtype=int)
print("a13: ",a13)

a14=np.ones((3,3),dtype=str)
print("a14: ",a14)

a15=np.eye(3)
print("a15: ",a15)

a16=np.diag([1,2,3])
print("a16: ",a16)