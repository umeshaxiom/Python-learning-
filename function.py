def fact(n):
    faact=1
    for i in range(n, n+1):
        faact*=i
    
    return faact
        

n=int(input("enter n "))
print(fact(n))
