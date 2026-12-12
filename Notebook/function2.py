def print_sum(a,b=2):
    s=a+b #6.9+2.0
    print("sum :",s)
    print(type(s))

print_sum(6.9)   

def print_sum(a,b):
    s=a+b 
    print("sum :",s)
    print(type(s))


c=int(input("first value :"))
d=int(input("second value :"))
print_sum(c,d)    

def mulNum(a,b):
    return (a*b)

a=int(input("first number :"))
b=int(input("second number :"))
value=mulNum(a,b) 
print("multiplication is :",value)   