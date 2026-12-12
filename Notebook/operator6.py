
#identity operator
x=[1,2,3]
y=x
z=[1,2,3]

#object1 is object2
print(x is y)#True
print(x is z)#False
print("\n")

#object1 is not object2
print(x is not y)#False
print(x is not z)#True

a=[10]
b=[10]
c=a 

a=["avi"]
b=["avi"]
c=a

# a=10,12.90,"avi"
# b=10,12.90,"avi"
# c=a

a=[10]
b=[20]
c=a

print(a is c)#True
print(a is not b)#True
print(c is a)#True
print(a is b)#False