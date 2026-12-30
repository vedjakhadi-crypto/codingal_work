class Parrot:
    species = "bird"

    def __init__(self,name,age):
        self.name=name
        if age <0:
            age = 0
        self.age = age

parrot_name = input("Enter the name of the first parrot: ")
parrot_age = int(input("Enter the parrot's age: "))

parOne = Parrot(parrot_name,parrot_age)

parTwo = Parrot("Kuku",5)

parG = Parrot("Ghost",100)

print(parOne.name,"is a ",parOne.species,"of age",parOne.age)
print(parTwo.name,"is a ",parTwo.species,"of age",parTwo.age)
print(parG.name,"is a ",parG.species,"of age",parG.age)