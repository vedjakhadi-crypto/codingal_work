import random
print("Welcome to the rock paper scisorrs game")


while True:
    play = ["rock","paper","scissors"]
    move = random.choice(play)
    u_move= input("Enter a choice between rock paper scissors")
    print("Computer chose:", move, "Player chose:", u_move)
    if u_move == "rock" and move == "scissors":
        print("You win!")
    elif u_move == "rock" and move == "paper":
            print("You lose!")
    elif u_move == "rock" and move == "rock":
            print("It's a draw!")
    elif u_move == "scissors" and move == "scissors":
            print("It's a draw!")
    elif u_move == "scissors" and move == "paper":
            print("You win!")
    elif u_move == "scissors" and move == "rock":
            print("You win!")
    elif u_move == "paper" and move == "rock":
                print("You win!")
    elif u_move == "paper" and move == "scissors":
                print("You lose!")
    elif u_move == "paper" and move == "paper":
                print("It's a draw!")
    else :
        print("Not valid")

