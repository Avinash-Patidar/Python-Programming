#Encapsulation
class Person:
    def __init__(self,name,age):
        print("code started...")
        self.name=name
        self.age=age

    def get_age(self):
        print(self.name," you are",self.age,"year old")

    def set_age(self,age1):
        if (age1>0):
            self.age=age1
        else:
            print("invalid age")

obj1=Person("google",22)

n=int(input("enter your age :"))
obj1.set_age(n)
obj1.get_age()                        