# fibonacci series=>0,1,1,2,3,5,8,13,21,34,55,.......................
# fib(n)=fib(n-1)+fib(n-2)

def fib(n):
    if(n==0 or n==1):
        return n
    else:    
        return fib(n-1)+fib(n-2)

n=int(input("enter whats term you want :"))
value=fib(n)
print(n," th term of fibonacci is :",value)
