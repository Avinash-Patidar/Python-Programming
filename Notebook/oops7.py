#Abstraction
class Car:
    def __init__(self):
        self.brk=False
        self.clutch=False
        self.acc=False

    def start(self):
        self.clutch=True
        self.acc=True
        print("car started...")

obj1=Car()
obj1.start()            