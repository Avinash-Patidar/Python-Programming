dictionary1={
    #key : value
    "name" : "apple",
    "age" : 22,
    "subjects" : {"name1" : "mosmbi","age1" :23},
    "subjects1" : {},
    "subjects2" : {
        #key : value
        "name2" : "mango",
        "age2" : 25,
        "marks":{
             #key : value
             "name3" : "avinash patidar"
        }
   }
}

print(dictionary1["subjects1"])
print(dictionary1["subjects2"]["marks"]["name3"])