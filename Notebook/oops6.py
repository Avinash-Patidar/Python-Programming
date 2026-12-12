class Person:
    @staticmethod
    def print_hello():
        print("hello my dear")
     
    @staticmethod
    def print_sum(a,b):
        sum=a+b 
        print("sum=",sum) 
    
    @staticmethod
    def print_name(name):
        print("name=",name)


# Person.print_hello()
# Person.print_sum(2,3)
# Person.print_name("avinash from india")

obj1=Person()
obj1.print_hello()
obj1.print_sum(2,3)
obj1.print_name("avinash patidar from gudrawan")            