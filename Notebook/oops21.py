# a+bi
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def __add__(self,obj2):
        self.real=self.real+obj2.real
        self.img=self.img+obj2.img

        return Complex(self.real,self.img)

    def __sub__(self,obj2):
        self.real=self.real-obj2.real
        self.img=self.img-obj2.img

        return Complex(self.real,self.img)

    def shownumbers(self):
        print(self.real,"+",self.img,"i")  

obj1=Complex(10,4)
obj1.shownumbers()
obj2=Complex(29,6)
obj2.shownumbers()
obj3=obj1+obj2
print("---sum of two complex numbers---",end=" ")
obj3.shownumbers()
obj4=obj1-obj2
print("---difference of two complex numbers---",end=" ")
obj4.shownumbers()


#dunder functions :-
# __init__()
# __add__()
# __sub__()
# __mul__()
# __truediv__()
# __mod__()
# __gt__()



# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img

#     def shownumbers(self):
#         print(self.real,"+",self.img,"i")  
    
#     def __sub__(self,obj2):
#         self.real=self.real-obj2.real
#         self.img=self.img-obj2.img

#         return Complex(self.real,self.img)


# obj1=Complex(3,4)
# obj1.shownumbers()          

# obj2=Complex(5,6)
# obj2.shownumbers()

# obj3=obj1-obj2
# print("---difference of two complex numbers---")
# obj3.shownumbers()