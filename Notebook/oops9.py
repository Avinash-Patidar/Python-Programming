class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def avg(self):
        sum=0
        for value in self.marks :
            sum=sum+value
        print(self.name,"average marks :",sum/3)    

list1=[95,96,97]
obj1=Student("avinash patidar",list1)       
obj1.avg() 

list2=[80,89,90]
obj2=Student("pinapple",list2)
obj2.avg()