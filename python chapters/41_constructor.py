class Employee:
    language = "Python" #class attribute
    salary = 1000000 #class attribute

    def __init__(self, name, salary, language): #dunder method which is automatically called when an object is created
        self.name = name
        self.salary = salary
        self.language = language 
        print("I am creating an object")

    def getInfo(self):
        print(f"Name is {self.name}, Salary is {self.salary}, Language is {self.language}")

    @staticmethod #self is not passed as an argument, it directly calls the method
    def greet():
        print("Good Morning")    


anisha = Employee("Anisha", 1000000, "Python")

print(anisha.salary, anisha.language) #1000000 Python