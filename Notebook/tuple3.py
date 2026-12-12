# tuple1=(22,34,34.56,"apple","hii")

print(tuple1[ : ])#all tuple element
print(tuple1[0 : 4])#(22,34,34.56,"apple")
print(tuple1[ : 4])

print(tuple1[3 : ])#("apple","hii")
print(tuple1[3 : 5])
print(tuple1[3 : len(tuple1)])

print(tuple1[-2 : -1])#("apple")
print(tuple1[ : -3])#(22,34)
print(tuple1[-4 : ])#(34,34.56,"apple","hii")

print(tuple1[-1 : ])#("hii",)