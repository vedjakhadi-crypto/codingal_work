a = ["1","2","2","3"]
s = set(a)
print(s)
print("Welcome to the school organiser")

name = input("What is your name?: ")
grade = int(input("What grade are you in?: "))
section = input("What section are you in: ")

student = (name,grade,section)

print("student: ", name)
print("grade and section: " ,grade,",",section)


monday = ["English","Science","Maths","Computer Science","Business Studies"]
tuesday = ["Science","Art","Drama","Maths","English"]

print("Monday: ", monday)
print("Tuesday: ", tuesday)

both = list(set(monday).intersection(set(tuesday)))
print("You have",both,"on both the days")

either = list(set(monday).union(set(tuesday)))
print("You have",either,"any day")

only_monday = list(set(monday)-set(tuesday))
print("You have",only_monday,"only on mondays")

one_day = list((set(monday)-set(tuesday)).union(set(tuesday)-set(monday)))
print("You have",one_day,"on only one day")