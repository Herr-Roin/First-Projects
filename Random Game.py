import random
Rint=random.choice(range(1,100,1))
Userchoice=int(input("choose your guess between 1 and 100"))
if Userchoice==Rint:
        print("You got it!")

while Userchoice!=Rint:
    if Userchoice<Rint:
        print("Higher")
        Userchoice=int(input("choose your guess between 1 and 100"))
    if Userchoice>Rint:
         print("Lower")
         Userchoice=int(input("choose your guess between 1 and 100"))
else:
     print("You got it!")
