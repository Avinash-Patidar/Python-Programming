class Person:
    name="avinash patidar"
    def __init__(self,age,marks_in_ss):
        print("program started...")
        self.age=age
        self.marks_in_ss=marks_in_ss

    def print_all(self):
        print(Person.name,"your age =",self.age,"and you get",self.marks_in_ss,"SGPA in second semester")
        # print(self.name,"your age =",self.age,"and you get",self.marks_in_ss,"SGPA in second semester")

    def print_hello(self):
        print("namaste dear")
        self.print_all() 
        print(Person.name)
        # print(Person.age) #error
        print(self.name)   

obj1=Person(22,8.5) 
#del obj1
obj1.print_hello()  

# del obj1

# del obj1.name
# print(obj1.name)

# del Person.name
# print(Person.name)

# del obj1.age
# print(obj1.age)

# del obj1.print_hello() #can't delete function call

