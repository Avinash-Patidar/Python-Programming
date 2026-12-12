class Account:
    #class_name.class_variable
    def __init__(self,balance,acc_no):
        self.balance=balance
        self.acc_no=acc_no

    # self.class_variable
    # self.function_name() -->empty,arguments(call by value)
    def debit(self,ammount1):
        self.balance=self.balance-ammount1
        print("Rs.",ammount1,"debited your acc_no ",self.acc_no)
        self.print_balance()

    def credit(self,ammount2):
        self.balance=self.balance+ammount2
        print("Rs.",ammount2,"credited your acc_no ",self.acc_no)
        self.print_balance() 

    def print_balance(self):
        print("total current balance :",self.balance)             

#class_name.function_name() -->empty,parameters(call by value)/arguments
obj1=Account(10000,676253)
obj1.debit(10000)
obj1.credit(100000)

# object_name.class_variable
# object_name.function_name() -->empty,arguments(call by value)/parameters
# object_name.function_name() -->empty/self,arguments(call by value)/parameters

