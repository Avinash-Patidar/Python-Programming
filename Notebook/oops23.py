class Order:
    def __init__(self,item,price):
        self.item=item
        self.price=price

    def __gt__(self,obj2):
        # print(self.price>obj2.price)
        return (self.price>obj2.price)

obj1=Order("tea",20)
obj2=Order("chips",15) 

obj1.__gt__(obj2)
print(obj1.__gt__(obj2))

# print(obj1>obj2)