class Car:
    color="black"
    def __init__(self,type):
        self.type=type
        print("in parent class....")

    @staticmethod
    def start():
        print("car started ...")

    @staticmethod
    def stop():
        print("car stoppad...")

class ToyotaCar(Car):
    def __init__(self,brand):
        self.brand=brand
        print("in child class...")
        super().start()
        super().__init__("electric")



obj1=ToyotaCar("fortuner")  
print(obj1.brand)      
print(obj1.type)
obj1.stop()