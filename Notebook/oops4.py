class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def print_age(self):
        print("age=",self.age)

    def print_name(self):
        print("name=",self.name)        


obj1=Person("avinash patidar",22)
obj1.print_age()
obj1.print_name()