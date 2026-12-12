def print_number(n):
    if(n==1):
        return 1
    else:    
        return print_number(n-1)+n

n=int(input("enter value of n :"))
value=print_number(n)
print("sum of first",n,"natural number is :",value)