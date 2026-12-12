class Person:
    def __init__(self):
        print("welcome inside __init__() function")
        print(type(self))

obj1=Person() #constructor calling       
print(type(obj1))