# syntax =>
# .join() function:-
# "separator".join(iterable)
# map(function,iterable1,iterable2,...)

list1=[12,2.3,"apple"]
list1=['a','p','p','l','e']
list1=[12,23,3,4]

result="".join(list1)
print(result)
print(type(result))

result=" ".join(map(str,list1))
print(result)

tuple1=("apple","banana","lemon")
tuple1=("delhi",22,3.4)

result=" | ".join(tuple1)
print(result)
print(type(result))

result=" | ".join(map(str,tuple1))
print(result)
