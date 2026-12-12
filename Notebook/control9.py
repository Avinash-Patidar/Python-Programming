for value in range(0,101,1):
    print(value)
print("--------------+++++-------------------")

for value in range(101):
    print(value)
print("--------------+++++-------------------")

for value in range(2,101,2):
    print(value)    
print("--------------+++++-------------------")

for value in range(100,0,-1):
    print(value)
print("--------------+++++-------------------")

n=int(input("enter the number :"))
sum=0
for value in range(1,n+1):
    sum+=value

print("sum is :",sum)
print("--------------+++++-------------------")

n=int(input("enter the number :"))
fact=1
for value in range(1,n+1):
    fact=fact*value

print("factorial is :",fact)    
print("--------------+++++-------------------")

number=int(input("enter the number :"))
old=True
for value in range(2,number):
    if(number%value==0):
        old=False
        break

if(old==True):
    print(number," is prime")
else:
    print(number, "is composite")    