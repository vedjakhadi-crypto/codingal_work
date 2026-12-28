print("Welcome to the library")

books = ["Charlote's Web","Holes","Matilda","The Jungle book"]
books.append("Wonder")
books.remove("The Jungle book")
books.sort()
print(books)

shelf_of = {"Charlote's Web":"c","Holes":"h","Matilda":"m","The Jungle book":"j"}
print(shelf_of)

def where_is():
    choice = input("Which book do you want to read? ")
    if choice in books:
        print("The book" ,choice,"is in shelf ",shelf_of.get(choice))
    else:
        print("This book isn't in this library")

where_is()

library_card = {"name":"Mrs Amruta","desk":"reading room","books today":len(books)}
print(library_card)