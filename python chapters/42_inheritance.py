class Employee:
    company = "ITC"
    def show(self):
        print(f"Name is {self.name} and the Salary is {self.salary}")

# class Programmer:
#     company = "Fiverr"
#     def show(self):
#         print(f"Name is {self.name}, Salary is {self.salary}")

#     def showLanguage(self):
#         print(f"Name is {self.name}and he is good with {self.language} language")

class programmer(Employee):
    company = "Fiverr"
    def showLanguage(self):
        print(f"Name is {self.name} and he is good with {self.language} language")

a = Employee()
b = programmer()
print(a.company, b.company)        