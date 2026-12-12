file=open("demo.txt","w+")
file.write("futere is best for you if you are devoted")
file.close()

file=open("demo.txt","w+")
data=file.read()
print(data)
file.close()

file=open("demo.txt","w+")
file.write("futere is best for you if you are devoted")
data=file.read()
print(data)
file.close()


file=open("demo.txt","w+")
data1=file.read()
print(data1)
file.write("avinash is best")
data=file.read()
print(data)
file.close()