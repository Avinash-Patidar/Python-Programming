def fact(n):
    if(n==0):
        return 1
    else:    
        return fact(n-1)*n

n=int(input("enter value of n :"))
value=fact(n)
print("factorial of",n," is :",value)