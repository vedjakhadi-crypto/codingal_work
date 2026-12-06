import random

print("Welcome to the number game")

num = random.randint(1,50)
attempts = 5

while attempts >0:
    attempts = attempts - 1
    num = random.randint(1,50)
    guess = int(input("Enter a guess: "))
    if num == guess:
        print("Correct")
    elif attempts > 0:
        print("Try  again.")
        print("You have", attempts,"attempts left")
    else:
        print("Sorry you have lost the game")
        print("The secret number is:" ,num)

    if attempts == 0:
        play = input("Do you want to keep playing?(yes or no)")
        if play == "yes":
            continue
        else:
            break
