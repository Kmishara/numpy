k=11
l=[]
for i in range(3):
    a=[]
    for j in range(3):
        a.append(k)
        k=k+1
    l.append(a)
print(l)
# convert the row and col
for i in range(len(l)):
    for j in range(len(l[0])):
        print(l[j][i],end=' ')
    print()