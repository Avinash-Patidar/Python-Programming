str1="i am $ but you are avinash i do not know why your name is so long"

length=len(str1)
print("string length is :",length)

print("-----------------------------------")
print(str1.endswith("long"))#True
print(str1.endswith("on"))#False
old=str1.endswith("ong")
print("boolean value :",old)
print("data_type :",type(old))

print("-----------------------------------")
print(str1.capitalize())
print("original string :",str1)
print("\n")
str1=str1.capitalize()
print("original string :",str1)

print("-----------------------------------")
print(str1.replace("a","o"))
print(str1.replace("avinash","happy"))

print("-----------------------------------")
print(str1.count("i"))
print(str1.count("am"))
value=str1.count("i")
print("value :",value)

print("-----------------------------------")
print(str1.find("am"))
print(str1.find("b"))
value=str1.find("a")
print("value :",value)
