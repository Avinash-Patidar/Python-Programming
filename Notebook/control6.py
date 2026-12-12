number=int(input("enter the number :"))

# i=1
# while i<=10:
#     print(number * i)
#     if(i==5):
#         break #loop terminator
#     i+=1
# else:
#     print("good morning avinash ")    


# fact=1
# i=1
# while i<=number:
#     fact=fact*i
#     i+=1

# print("factorial is :",fact)

old=True
i=2
while i<number:
    if(number%i==0):
        old=False
        break
    i+=1

if(old==True):
    print(number," is prime")   
else:
    print(number," is non prime or composite")     
