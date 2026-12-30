class Parrot:
    species = "bird"
#This is the initialize constructor
    def __init__(self,name,age):
        self.name = name
        if age > 16 or age<0:
            age = 0
        self.age = age


name = input("Enter your choice for the parrots name: ")
age = int(input("Enter the parrot's age: "))

parOne = Parrot(name,age)

parTwo = Parrot("Kuku",5)

parG = Parrot("Ghost",100)

print(parOne.name,"is a ",parOne.species,"of age",parOne.age)
print(parTwo.name,"is a ",parTwo.species,"of age",parTwo.age)
print(parG.name,"is a ",parG.species,"of age",parG.age)

