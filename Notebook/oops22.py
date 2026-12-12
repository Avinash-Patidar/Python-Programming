class Circle:
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        self.area1=((22/7)*self.radius*self.radius)    
        # print("area of circle :",self.area1)
        
    def perimeter(self):
        self.perimeter1=(2*(22/7)*self.radius)
        # print("perimeter of circle :",self.perimeter1)


obj1=Circle(7)
obj1.area()
print(obj1.area1)
obj1.perimeter()
print(obj1.perimeter1)