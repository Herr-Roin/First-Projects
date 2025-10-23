i = 1

while i <= 25:
    fizz = (i % 3 == 0)
    buzz = (i % 5 == 0)
    fizzbuzz = (i % 3 == 0 and i % 5 == 0)
    none = not (fizz or buzz or fizzbuzz)

    print(i)
    a = input("Your guess? ").strip().lower()

    if (a == "fizz" and fizz) or (a == "buzz" and buzz) or \
       (a == "fizzbuzz" and fizzbuzz) or (a == "none" and none):
        print("Correct!")
    else:
        print("Failure")

    i += 1


        





