a=int(input("Enter a number to check if its prime"))
b=range(2,a-1,1)
for Element in b:
    c=a%Element
    if c==0:
        print("Your input is not a prime number")
        break
else:
    print("Your input is a prime number")


        

