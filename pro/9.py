k=11
l=[]
for i in range(3):
    a=[]
    for j in range(3):
        a.append(k)
        k=k+1
    l.append(a)
print(l)
# reverse the row and col
for i in range(len(l)-1,-1,-1):
    for j in range(len(l[0]) -1,-1,-1):
        print(l[i][j],end=' ')
    print()