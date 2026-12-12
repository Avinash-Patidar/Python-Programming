class Grandfather:
    name="Mr. orange"
    age=70

class Father(Grandfather):
    name1="Mr. narangi"
    age1=50

class Son(Father):
    #default constructor
    name2="Mr. mosmbi"
    age2=25

obj1=Son()
print(obj1.name) 
print(obj1.age)   
print(obj1.name1)
print(obj1.age1)
print(obj1.name2)
print(obj1.age2)
