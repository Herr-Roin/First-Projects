import random as ran
lis=["analogy","better","nothing","hello","friend","python","chainsaw","usefully"]
word=list(ran.choice(lis))
N=0
remain=[" _ "]*len(word)
print("Welcome to Hangman! You have 8 tries to complete a word or guess a letter!")
print("The word has ", len(word), "letters")
print("".join(remain))

while N<=8:
    user=input("enter your guess: ")
    
    if list(user)==word:
        print("You won! The word was: ", "".join(word))
        break
    
    if user not in word:
        N=N+1
        print("Your guess is wrong, the score is", N)
        continue
    
    if user in word:
        N=N+1
        print("Your guess is correct!")
        for i in range(len(word)):
            if user==word[i]:
               remain[i]=user
    print("The score is ", N, "and the word so far", " ".join(remain))    
else:
     print("You lost ): The word was: ", "".join(word))

print("---end---")

        