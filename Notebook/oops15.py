# class Person:
#     name="avinash patidar"
    
#     def changeName(self,name):
#         self.name=name 

# obj1=Person()
# print(obj1.name)
# print(Person.name) 

# obj1.changeName("apple is good for health")
# print(obj1.name)
# print(Person.name)

class Person:
    name="avinash patidar"
    
    def changeName(self,name,age):
        self.name=name
        self.age=age
        
        Person.name=name
        self.__class__.name=name
        Person.age=age
        self.__class__.age=age

        print(self.age)
        print(self.name)

        print(Person.name)
        print(Person.age)

obj1=Person()
print(obj1.name)
print(Person.name)
obj1.changeName("apple is good for health",22)
print(obj1.age)

print(Person.age)
print(Person.name)