class Person:
    name="avinash patidar"
    
    @classmethod
    def changeName(cls,name,age):
        cls.name=name
        cls.age=age

        print("IC name=",Person.name)
        print("IC age=",Person.age)

obj1=Person()
print("BC name =",Person.name)
print("BC name =",obj1.name)
obj1.changeName("apple is good for health",22)

print("OC name=",Person.name)
print("OC age=",Person.age)

print(obj1.age)
print(obj1.name)