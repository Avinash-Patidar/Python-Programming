def print_list(values):
    print(len(values))
    for value in values:
        print(value,end=" ")
    
    print("\n")



str1="avinash is best over entire universe"
list1=["ananas",25,"apple",35,"mango",45,"onion",5,"allright"]
tuple1=("google",8.5,"apple",9.0,"microsoft",7.5,"jp morgan",8.5,"allright")

print_list(str1)    
print_list(list1)   
print_list(tuple1)     

print("----------------------------------------------------------------------------")
# str1="avinash"
# list1=["delhi","gurgaon","haryana","chennai","madras"]
# tuple1=(22,23.4,"apple","gold ic cold")

# i=0
# while i<len(str1):
#     print(str1[i],end=" ")
#     i+=1

# for value in tuple1:
#     print(value,end=" ")

# for value in range(len(str1)):
#     print(str1[value],end=" ")