class Student:
    def __init__(self,maths,physics,chemistry):
        print("program started...")
        self.maths=maths
        self.physics=physics
        self.chemistry=chemistry
    
    @property
    def calPercentage(self):

        self.percentage=str((self.maths+self.physics+self.chemistry)/3)+"%"
        # return str((self.maths+self.physics+self.chemistry)/3)+"%"

        print("percentage is :",self.percentage)
        print(type(self.percentage))

obj1=Student(95,96,97)
obj1.calPercentage
# print("percentage :",obj1.calPercentage)
obj1.physics=90
print("change marks: ",obj1.physics)
obj1.calPercentage
# print("percentage :",obj1.calPercentage)