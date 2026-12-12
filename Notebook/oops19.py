# print(1+2)
# print(2.05+3.95)
# print("avinash"+" patidar") #concatenete
# print([12,3.4,"apple"]+[45,8.9,"banana"]) #merge

#a+bi
# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img

#     def shownumbers(self):
#         print(self.real,"+",self.img,"i")  
    
#     def add(self,obj2):
#         self.real=self.real+obj2.real
#         self.img=self.img+obj2.img
#         print("--sum of two complex numbers--") 
#         self.shownumbers()


# obj1=Complex(3,4)
# obj1.shownumbers()          

# obj2=Complex(5,6)
# obj2.shownumbers()

# obj1.add(obj2)


class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def shownumbers(self):
        print(self.real,"+",self.img,"i")  
    
    def sub(self,obj2):
        self.real=self.real-obj2.real
        self.img=self.img-obj2.img
        print("--difference of two complex numbers--") 
        self.shownumbers()


obj1=Complex(3,4)
obj1.shownumbers()          

obj2=Complex(5,6)
obj2.shownumbers()

obj1.sub(obj2)
