class Employee:
    language = "Python" #class attribute
    salary = 10000 #class attribute

    def getInfo(self):
        print(f"Name is {self.name}, Salary is {self.salary}, Language is {self.language}")
    @staticmethod 
    def greet():
        print("Good Morning")    


ben = Employee()
ben.name = "Ben"
ben.language = "Java"

# ben.getInfo() 
Employee.getInfo(ben)
ben.greet()
# ben.greet() #error without self

# self is a reference to the current instance of the class
