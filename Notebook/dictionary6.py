#all dictionary methods
dictionary1={
    #key : value
    "name" : "apple",
    "age" : 22,
    "subjects" : {
        #key : value
        "name1" : "mango",
        "age1" : 25
   }
}

# value=len(dictionary1)
# print("length of dictionary :",value)

# print(dictionary1.keys())
# print(list(dictionary1.keys()))
# # print(len(list(dictionary1.keys())))
# pairs=list(dictionary1.keys())
# print(pairs[0])
# print(pairs[3])

# print(dictionary1.values())
# print(list(dictionary1.values()))
# pairs=list(dictionary1.values())
# print(pairs[0])
# print(pairs[3])


# print(dictionary1.items())
# print(list(dictionary1.items()))
# pairs=list(dictionary1.items())
# print(pairs[0])
# print(pairs[3])

# print(dictionary1["name"])
# print(dictionary1.get("name"))
# print(dictionary1["surname"])#error
# print(dictionary1.get("surname"))#None


# new_dictionary={"wear" : "clothes"}
# new_dictionary={}
new_dictionary={
    "face" : "brown",
    "height" : 6.2,
    "name" : "pilot"
    }

dictionary1.update(new_dictionary)
print("old dictionary :\n",dictionary1)