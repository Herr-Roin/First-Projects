#Simple RPG game "PropabilityRPG"
import random as ran

class Player:
    def __init__(self, name, health, Class, xp):
        self.name = name
        self.health = health
        self.Class = Class
        self.xp = xp
        if self.Class==0:
            self.atkdamage = 10
            self.specdamage = 50
        if self.Class==1:
            self.atkdamage = 15
            self.specdamage = 60
        if self.Class==2:
            self.atkdamage = 20
            self.specdamage = 65
            
    def atk(self):
        enemy.health= enemy.health - self.atkdamage
        print(f"Attack successfull, the enemy has {enemy.health}LP ")
        
    def specatk(self):
        enemy.health= enemy.health - self.specdamage
        print(f"Attack successfull, the enemy has {enemy.health}LP ")
        
    def check_death(self):
        if player.health<=0:
            return True
        else:
            return False
        
    def check_level(self):
        if player.Class==2:
            return 0
        if player.xp>=200:
            player.xp=0
            player.Class+=1
            print(f"You leveled up, your level is {player.Class} !")
            
    def get_stats(self):
        print((f"your stats are\n name {player.name} \n health {player.health} \n XP {player.xp} \n level {player.Class}\n healing equ {healing_equipment}"))
        
        
player=Player(input("What is your name"), 100, 0, 0)


class Enemy:    
    def __init__(self, name, Class, health, atkdamage, specdamage, killxp):
        self.name = name
        self.Classs = Class
        self.health = health
        self.atkdamage = atkdamage
        self.specdamage = specdamage
        self.killxp = killxp
                
    def atk(self):
        player.health = player.health - self.atkdamage
        print(f"You have been attacked, your health is now {player.health}")
        
    def specatk(self):
        player.health = player.health - self.specdamage
        print(f"You have been attacked, your health is now {player.health}")
        
    def check_death(self):
        if enemy.health<=0:
            player.xp+=self.killxp
            return True
        else:
            return False
        
#enemy definition and list begin
Brawler=Enemy("brawler", 0, 30, 20, 30, 10)
HeavyBrawler=Enemy("heavy brawler",0, 50, 10, 20, 10)
Magician=Enemy("Magician", 0, 10, 30, 40, 60)
Sensei=Enemy("Sensei", 0, 10, 40, 40, 70 )
enemylist=[Brawler,HeavyBrawler, Magician, Sensei]
#ememy list end

#Equipment list start
healing_equipment=0
#Equipment list end


tworan= [0,1]
chance_5=[0,1,2,3,4]

while player.health>=1:
    gencom=input("Press enter to start a search, type exit to stop the game. Type data to see your stats and use equipment ")
    random=ran.choice(tworan)
    
    if gencom=="exit":
        print("thank you for playing the game")
        break
    
    if gencom=="data":
        player.get_stats()
        healquest = input("Type heal to use healing equipment, press enter to search for monsters ")
        if healing_equipment>=1 and healquest=="heal" and player.health<100:
            player.health+=50
            healing_equipment-=1           
            print(f"healing successfull, your health is now {player.health}") 
            continue
        elif healing_equipment==0 and healquest=="heal":
            print("Yo dumbass got no usable healing equipment, you are now going to search for monsters ")
        else: 
            continue

    if ran.choice(tworan)==0:
        enemy=ran.choice(enemylist)
        print(f"You spottet a {enemy.name}!")
        choice=input("Enter engage to fight, enter run to try to get away ")
        
        if choice=="run" and random==1:
            print("You managed to run away.")
            continue
        elif choice=="run" and random!=1:
            print("Runaway failed")
        
        if choice=="engage" or random==0:
            print(f"you have engaged {enemy.name}")
            while enemy.check_death()==False:
                action=input("Nowhere to run! Type attack(0.8 success rate) or specialattack(0.2 success rate) to defend! ")
                
                if player.check_death()==True:
                    print("Lmao you dead")
                    break
                
                if action=="attack" and ran.choice(chance_5)!=4:
                    player.atk()
                elif action=="attack" and ran.choice(chance_5)==4:
                    enemy.atk()       
                elif action=="specialattack" and ran.choice(chance_5)==4:
                    player.specatk()
                elif action=="specialattack" and ran.choice(chance_5)!=4:
                    enemy.atk()   
                else: print("Neither of you hit each other!")
            else:
                print("You got him")
                if enemy.check_death()==True and ran.choice(chance_5)==4:
                    healing_equipment+=1
                    print("You found healing equipment!")
                player.check_level()
                continue
            
    elif ran.choice(chance_5)==4:
        healing_equipment+=1
        print("you found a healing material!")            
    else:
         print("you found nothing")
         continue       
#things to add:
#Special effects