class Programmer:
    company = "Microsoft"

    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language

p1 = Programmer("Rohan", 25000, "Python")
print(p1.name, p1.salary, p1.language, p1.company)

p2 = Programmer("Rasik",35000, "java")
print(p2.name, p2.salary, p2.language, p2.company)

p3 = Programmer("Riya", 20000, "c++") 
print(p3.name, p3.salary, p3.language, p3.company)

