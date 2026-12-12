set1={15,23.4,"lotus","goldenjobley"}
# null_set=set()

set1.add(19)
set1.add("allright")
set1.add((23,12,"allright"))

set1.remove("lotus")
set1.remove(14) #error

set1.clear()
print(set1) #set()

print(set1.pop())
print("our set is :",set1)

set1={1,2,3,"apple","banana",(1,23.4,"app")}
set2={3,4,5,"apple",(1,23.4,"app")}
set3=set1.union(set2)
set4=set1.intersection(set2)
print("union :",set3)
print("intersection :",set4)