#we are defining the class here and once that happens the entire class executes one time
class Student:
    print("Welcome")
    print("This whole class is executing")
    school = "The Truth Wood School"

    def intro(self):
        return "Student studies in: "+ self.school


    def info(self):
        return "The name of the student is  {self.name} and the grade they study is in: {self.grade}"



gyan = Student()
gyan.name = "Gyan Abhijeet"
gyan.grade = int(input("Enter the grade of Gyan: "))
print(gyan.intro)
ved = Student()
ved.name = "Ved Jakhadi"
ved.grade = 9
print(ved.intro)