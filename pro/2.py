k=11
l=[]
for i in range(3):
    a=[]
    for j in range(3):
        a.append(k)
        k=k+1
    l.append(a)
print(l)
l=[[11,12,13],[14,15,16],[17,18,19]]
# convert 2d into matrix
for i in range(len(l)):
    for j in range(len(l[0])):
        print(l[i][j],end=' ')
    print()