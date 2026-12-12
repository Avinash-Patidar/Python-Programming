def print_number(n):
    if(n==0):
        return
    print(n,end=" ")
    print_number(n-1)
    print("hi avinash")

n=int(input("enter value of n :"))
print_number(n)
