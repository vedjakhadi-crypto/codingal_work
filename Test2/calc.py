print("Welcome to the calculator program!")

num = int(input("Enter a whole number: "))
num2 = int(input("Enter another whole number: "))
operation = input("Enter the operation you want to do with those numbers (+,-,x,/): ")

def add(num1,num2):
    return(num1 + num2)
def substract(num1,num2):
    return(num1 - num2)
def multiply(num1,num2):
    return(num1 * num2)
def divide(num1,num2):
    return(num1 / num2)
addition = add
sustraction = substract
product = multiply
division = divide
if operation == "+":
    print("The addition of", num, "and", num2,"is",addition)
elif operation == "-":
    print("The substraction of", num, "and", num2,"is",sustraction)
elif operation == "x":
    print("The product of", num, "and", num2,"is",product)
elif operation == "/":
    print("The division of", num, "and", num2,"is",division)
elif  ZeroDivisionError:
    print("Cannot divide by 0")
else:
    print("Input invalid")

