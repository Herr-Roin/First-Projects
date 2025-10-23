#calculator
i=input("Enter your operation here (add, subtract, multiply, divide, root,power)")
import numpy as np

if i=="add" or i=="subtract" or i=="multiply" or i=="divide":
    x=int(input("Enter your first number"))
    y=int(input("Enter your second number"))
    if i=="add":
        def add(x,y):
            z = x + y
            return z
        print(add(x,y))

    if i=="subtract":
        def subtract(x,y):
            z = x - y
            return z
        print(subtract(x,y))

    if i=="multiply":
        def multiply(x,y):
            z = x * y
            return z
        print(multiply(x,y))

    if i=="divide":
        def divide(x,y):
            z= x / y
            return z 
        print(divide(x,y))

if i=="root":
    a=float(input("Enter number to take root"))
    b=np.arange(a-1,1.0,-0.0001)
    for elements in b:
        while not elements*elements>a:
          if elements*elements>a-0.001:
             print(elements)
             break

if i=="power":
    x=int(input("Enter base"))
    n=int(input("Enter power"))
    def power(x,n):
        z= np.power(x,n)
        return z
    print(power(x,n))
    
            




        
    
            
                 
        
            

    