list1=[1,2,78,"apple",89.9,23.9,"hi"]

length=len(list1)
print("length of list :",length)

list1=list1.append(6)
print(list1.append(6))
list1.append("avi")
print("new list :",list1)
print(type(list1))

list1.sort()
list1.sort(reverse=True)
print("new list :",list1)

list1.reverse()
print("new list :",list1)

copy_list1=list1.copy()
print(type(copy_list1))
print("new list :",copy_list1)

list1.insert(0,"ish")
list1.insert(3,"ish")
list1.insert(2,"ish")
list1.insert(-1,"ish")
list1.insert(-4,"ish")
list1.insert(-3,"ish")
print("new list :",list1)

list1.remove("apple")
print("new list :",list1)

list1.pop(-1)
list1.pop(0)
print("new list :",list1)
