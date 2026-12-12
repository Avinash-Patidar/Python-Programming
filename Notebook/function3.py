def fact(number):
    fact=1
    for value in range(1,number+1):
        fact*=value

    print("factorial of ",number,"is =",fact)    

num=int(input("enter the number :"))
fact(num)