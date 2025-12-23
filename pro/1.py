k = 11
l = []
a = []  
for i in range(3):        
                  
    for j in range(3):    
        a.append(k)
        k += 1
    l.append(a)
    a = []  
print(l)
# ek list bnaye a to vo 1d list ho gya 
# ab vo a list ko or ek list m append kr dege to vo 2d list ho jayega