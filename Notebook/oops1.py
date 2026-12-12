class Student:
    name="avinash patidar"
    age=22
    marks=8.5
    list1=[12,23.4,"apple"]
    tuple1=(13.4,"banana",67)

obj1=Student()
print(obj1.marks)
print(obj1.list1)
print(obj1.tuple1) 
print(Student.name)   

Student.name="amrud"
obj1.age=23

print("new age :",obj1.age)
print("new name :",obj1.name)
print("new name :",Student.name)