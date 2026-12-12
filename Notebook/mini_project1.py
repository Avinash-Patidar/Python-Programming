# import random
# random.randint(a,b)

import random
number=random.randint(1,100)

while True:
    userChoice=input("enter your choice or Quit:")
    if(userChoice=="Quit"):
        break
    
    userChoice=int(userChoice)
    if(userChoice==number):
        print("Success :matched number!!")
        break

    elif(userChoice<number):
        print("your choice was too small.Take another choice")
   
    else:
        print("your choice was too bigger.Take another choice")

print("-----GAME OVER---------")
