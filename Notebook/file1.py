file=open("demo.txt","r")
data=file.read()
print(data)
print(type(data))

file.close()

file=open("demo.txt","r")
data=file.read(5)
print(data)
print(type(data))

file.close()

file=open("demo.txt","r")
line1=file.readline()
print(line1)
line2=file.readline()
print(line2)

file.close()

file=open("demo.txt","r")
line1=file.readlines()
print(line1)

file.close()


file=open("demo.txt","r")
data=file.read()
print(data)
line1=file.readline()
print(line1)

file.close()
