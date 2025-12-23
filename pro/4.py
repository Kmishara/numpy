k=11
l=[]
for i in range(3):
    a=[]
    for j in range(3):
        a.append(k)
        k=k+1
    l.append(a)
print(l)
# convert into matrix and print diagonals
for i in range(len(l)):
    for j in range(len(l[0])):
        if i+j==len(l)-1:
            print(l[i][j],end=' ')
    print() 