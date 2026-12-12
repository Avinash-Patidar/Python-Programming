class Add:
    def addition(self,a,b):
        sum=a+b
        print("sum of",a,"and",b,"is=",sum)

class Sub:
    def subtraction(self,a1,b1):
        sub=a1-b1
        print("difference of",a1,"and",b1,"is=",sub)

class Mul:
    def multiplication(self,a2,b2):
        mul=a2*b2
        print("multiply of",a2,"and",b2,"is=",mul)        

class Div:
    def division(self,a3,b3):
        div=a3/b3
        print("division of",a3,"and",b3,"is=",div)

class Operation(Add,Sub,Mul,Div):
    def __init__(self):
        print("welcome in child class...")

        super().addition(2,3)
        super().subtraction(5,2)
        super().multiplication(2,3)
        super().division(4,2)

obj1=Operation()                