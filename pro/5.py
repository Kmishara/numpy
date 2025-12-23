k=11
l=[]
for i in range(3):
    a=[]
    for j in range(3):
        a.append(k)
        k=k+1
    l.append(a)
print(l)
# difference between 2 diagonals
diff=0
sum1=0
sum2=0
for i in range(len(l)):
    for j in range(len(l[0])):
        if i==j:
            sum1=sum1+l[i][j]
    for j in range(len(l[0])):
        if i+j==len(l)-1:
            sum2=sum2+l[i][j]
diff=sum1-sum2
print(diff)   