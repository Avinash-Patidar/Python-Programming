# import random
# random.randint(a,b)
# random.choice(sequence)

# import string
# string.ascii_letters
# string.ascii_lowercase
# string.ascii_uppercase
# string.digits
# string.punctuation

import string
import random

pass_len=8
choseValue=string.ascii_letters+string.digits+string.punctuation

# list comprehension
password="".join([random.choice(choseValue) for value in range(pass_len)])

# password=""
# for value in range(pass_len):
#     password=password+random.choice(choseValue)
  
print("system generated password of ",pass_len,"digits is :",password)