i=1
while i<=10:
    print(i)
    if(i==5):
        break #loop terminator
    i+=1

i=1
while i<=10:
    if(i==5):
        i+=1
        continue #current iteration terminator and continue for next iteratin
    print(i)
    i+=1    