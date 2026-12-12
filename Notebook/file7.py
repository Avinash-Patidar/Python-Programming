with syntax :-
with open("file_name","mode") as variable_name :
    #operations on file

with open("example.txt","r") as file :
    data=file.read()
    print(data)

with open("example.txt","w") as file :
    file.write("patidar brothers namaste to all")


with open("example.txt","a") as file :
    file.write(" and whats your dream")

with open("example.txt","r+") as file:
    file.write("avinash")
    data=file.read()
    print(data)

with open("example.txt","w+") as file :
    data=file.read()
    print(data)
    file.write("and you are also best")
    data1=file.read()
    print(data1)

with open("example.txt","a+") as file :
    data=file.read()
    print(data)
    file.write(" and you are also best")
    data1=file.read()
    print(data1)
