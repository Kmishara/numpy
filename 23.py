import numpy as np
l=[[10,20,30],[40,50,60],[70,80,90],[100,110,120]]
a=np.array(l)
print(a[0])
print(a[0][2])
print(a[:3,:2])
print(a[:,2])
print(a[1: ,1:])
print(a[1,1:])
print(a[...,1])