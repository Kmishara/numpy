k=11
l=[]
for i in range(3):
    a=[]
    for j in range(3):
        a.append(k)
        k=k+1
    l.append(a)
print(l)
# middle col
for i in range(len(l)):
    for j in range(len(l[0])):
        if j == len(l)//2:
            print(l[i][j],end=' ')
    print()