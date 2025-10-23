import random
N=0
enemy = ["rock", "paper", "scissors"]
while -5<N<5:
    user=input("choose your counter")
    a=random.choice(enemy)

    if user=="rock" and a==enemy[2]:
        N=N+1
    if user=="rock" and a==enemy[1]:
            N=N-1
    if user=="paper" and a==enemy[0]:
         N=N+1
    if user=="paper" and a==enemy[2]:
         N=N-1
    if user=="scissors" and a==enemy[1]:
         N=N+1
    if user=="scissors" and a==enemy[0]:
         N=N-1
    
    print("the computer chose", a, ", the current score is", N)
else:
     if N==5:
          print("Congrats, you won")
     if N==-5:
          print("Haha you failure you lost")

    
     



