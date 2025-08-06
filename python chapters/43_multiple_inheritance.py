class Employee:
    company = "ITC"
    def show(self):
        print(f"Name is {self.company}")

class Coder:
    language = "Python"
    def printLanguage(self):
        print(f"Language is {self.language}") 

class programmer(Employee, Coder):
    company = "Fiverr"
    def showLanguage(self):
        print(f"Name is {self.company} and he is good with {self.language} language")

a = Employee()
b = programmer() 

b.show()
b.printLanguage()
b.showLanguage()


       