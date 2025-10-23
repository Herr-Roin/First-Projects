class Owner:
    def __init__(self, name, age, balance):
        self.name= name
        self.age= age
        self.balance= int(balance)
        
    def age_verify(self):
        if self.age>18:
            return True
        else:
            return False
    
    def get_balance(self):
        print(self.balance)
        
    def get_data(self):
        print("Name: ",self.name)
        print("Age: ", self.age)
        
    def deposit(self):
        amount_deposit = int(input("Enter your amount to deposit "))
        self.balance= self.balance + amount_deposit
        print("Your balance has been updated to: ", self.balance)
        
    def withdraw(self):
        amount_withdraw=int(input("How much do you want to withdraw?"))
        if (self.balance - amount_withdraw)<0:
            print("You cannot perform a overdraft, choose a lower amount!")
        else:
            self.balance = self.balance - amount_withdraw
            print("Your balance has been updated to: ", self.balance)
        
print("Welcome to getty balance, type help to recieve commands, type exit to exit the program ")  
user=""     
while user!="exit":
    user=input("Enter your command. ")
    if user=="help":
        print("register - to make an account\nlogin - to login and do one of the following\nbalance\ndata\ndeposit\nwithdraw")
    
    if user=="register":
        register=input("enter your name")
        print("Hello ",register)
        userage=input("how old are you")
        userbalance=input("What is your balance")
        Ow1=Owner(register,userage,userbalance)
        
        if Ow1.age_verify==False:
            print("you are too young")
            break
        else:
            print("Your account was created")
    
    if user=="login":
        if register!=Ow1.name:
            print("You are not registered!")
            continue
        
        login=input("Enter your name to login")
        if login==Ow1.name:
            print("Welcome ",login,)
            command=""
            while command!="logout":
                command=input("What can we do for you? Type logout to log out")
                if command=="balance":
                    Ow1.get_balance()
                
                if command=="data":
                    Ow1.get_data()
                    
                if command=="deposit":
                    Ow1.deposit()
                    
                if command=="withdraw":
                    Ow1.withdraw()
            else:
                continue
print("---Program end---")
            

                
            