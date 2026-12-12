def exchange(value_inr):
    value_usd=(value_inr)/83
    #83inr=1usd
    print(value_inr,"INR=",value_usd,"USD")

value_inr=int(input("enter indians rupees :"))
exchange(value_inr)


def exchange(value_usd):
    #83INR=1USD
    value_inr=83*value_usd

    print(value_usd,"USD=",value_inr,"INR")

value_usd=int(input("enter united state dollar :"))
exchange(value_usd)
