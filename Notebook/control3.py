# # syntax
# if(condition1):
#     if(condition2):
#         statement block1
#     else:
#         statement block2
# else:
#     if(condition3):
#         statement block3
#     else:
#         statement block4

num1=int(input("first number :"))
num2=int(input("second number :"))
num3=int(input("third number :"))

if(num1>num2):
    if(num1>num3):
        print("first number is greatest")
else:
    if(num2>num3):
        print("second number is greatest")
    else:    
        print("third number is greatest")            