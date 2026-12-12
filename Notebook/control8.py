# syntax :-
# for variable_name in data_type_name :
#     statement block1
#else:
#     statement block2

str1="avinash patidar"
for value in str1:
    print(value)

list1=[12,23.45,"apple","village"]
for value in list1:
    print(value)

tuple1=(13,76,"nest","silver")
for value in tuple1:
    print(value)


list1=[12,3.4,"australia","nikobar"]
i=0
while i<len(list1):
    print(list1[i])
    i+=1