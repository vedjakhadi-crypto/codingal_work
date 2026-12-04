#Intro
print("Welcome to the pizza night")

#Part1
name = input("What is your name?: ")
print("Hi",name)
num = int(input("How many people are eating from your side?: "))

#Part2
pizza = ["Veggie Supreme","Pepperino","BBQ Chicken","Margherita"]
price = [8.00,11.00,10.99,7.00]

i = 1
for i in range(len(pizza)):
    print(i+1,".",pizza[i],"£",price[i])
    i = i+1

#Part3
cost = 0
while True:
    choice = int(input("Please enter a number according to your pizza choice: "))
    if choice > 4 or choice < 0:
        print("Please choose a number between 1 and four according to the pizza options above")
        continue
    quantity = int(input("How many of those do you want?: "))
    cost = quantity*(price[choice-1])+cost
    print("Your total cost is", cost)
    x = input("Do you want to continue ordering(choose yes or no)?: ")
    if x == "yes":
        continue
    else:
        break

#Part 4
if quantity > 3:
    member = input("Are you a member our pizza shop?(yes or no): ")
    if member == "yes":
        discount = (cost*0.1)
        print("Discount = ", discount )
        total_cost = cost-discount
        print("Your total cost is", total_cost)
    else :
        discount = (cost*0.05)
        print("discount =",discount )
        total_cost = cost - discount
        print("Your total cost is", total_cost)
else:
    print("Your total bill is ",cost)

