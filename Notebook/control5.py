num1=int(input("first number :"))
num2=int(input("second number :"))
num3=int(input("third number :"))
num4=int(input("fourth number :"))

# if(num1>num2):
#     if(num1>num3 and num1>num4):
#         print("first is greatest",num1)
#     elif(num3>num4):
#         print("third is greatest",num3)
#     else:
#         print("fourth is greatest",num4)  
# else:
#     if(num2>num3 and num2>num4):
#         print("second is greatest",num2) 
#     elif(num3>num4):
#         print("third is greatest",num3)
#     else:
#         print("fourth is greatest",num4)  

if(num1>num2 and num1>num3 and num1>num4):
    print("first is greatest",num1)   
elif(num2>num3 and num2>num4 and num2>num1):
    print("second is greatest",num2)
elif(num3>num2 and num3>num4 and num3>num1):
    print("third is greatest",num3) 
else:
    print("fourth is greatest",num4)                