class Person:
    __name="avinash patidar"
    def __init__(self,age,marks_in_ss):
        self.__age=age
        self.__marks_in_ss=marks_in_ss

    def __print_all(self):
        print(Person.__name,"your age =",self.__age,"and you get",self.__marks_in_ss,"SGPA in second semester")
        # print(self.name,"your age =",self.age,"and you get",self.marks_in_ss,"SGPA in second semester")

    def print_hello(self):
        print("namaste dear")
        self.__print_all() 
        print(Person.__name)
        # print(Person.__age) #error
        print(self.__name)   

obj1=Person(22,8.5)    
obj1.print_hello()  

