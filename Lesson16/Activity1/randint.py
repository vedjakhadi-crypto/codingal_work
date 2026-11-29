import random
print("Welcome to the Random number program")



n = random.randint(1,5)

print("You have 2 guesses")


num = int(input("Guess a whole number between 1-5: "))

if n == num :
    print("Your guess was right!")
else:
    num = int(input("Guess a whole number between 1-5: "))
    if num == n:
        print("Your guess is correct!")
    else:
        print("Sorry!Your guess was wrong and your chances are finnished")