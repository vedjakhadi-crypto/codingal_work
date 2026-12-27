#we are defining the class here and once that happens the entire class executes one time
class Student:
    print("Welcome")
    print("This whole class is executing")
    school = "The Truth Wood School"
    grade = 12
#when the indentation ends the older code snippet ends 

#Two objects for student class is created. Which apparently means that two students are created based oour class blueprint
gyan = Student()
ved = Student()

print("The type of bith these objects are:",type(gyan),type(ved),type(Student.grade))

print("Shcools and grade for Gyan: ",Student.school,Student.grade)
print("Shcools and grade for Ved: ",Student.school,Student.grade)

c_Grade = int(input("Enter your new grade: "))

ved.grade = c_Grade
print("Shcools and grade for Gyan: ",gyan.school,gyan.grade)
print("Shcools and grade for Ved: ",ved.school,ved.grade)

#Class variable is changed here using the class itself but earlier it was done using object
Student.school = "Kendriya Vidyalay"
print("Shcools and grade for Gyan: ",Student.school,Student.grade)
print("Shcools and grade for Ved: ",Student.school,Student.grade)

