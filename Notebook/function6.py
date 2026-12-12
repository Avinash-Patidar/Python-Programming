def print_hello(n):
    if(n==0):
        return
    print("hello")
    print_hello(n-1)

n=int(input("enter value of n :"))
print_hello(n)
