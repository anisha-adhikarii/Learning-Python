class Employee:
    language = "Python" #class attribute
    salary = 10000 #class attribute

ben = Employee()
ben.name = "Ben" #instance attribute
print(ben.salary, ben.language, ben.name)  

rohan = Employee()
rohan.name = "Rohan" #object attribute
print(rohan.salary, rohan.language, rohan.name)

#here name is instance attribute and language and salary are class attributes
