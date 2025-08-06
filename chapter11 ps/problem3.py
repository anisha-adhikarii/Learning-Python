class Employee:
    salary = 1000
    increment = 10
    @property
    def salaryAfterIncrement(self):
        return (self.salary + self.salary * (self.increment/100))
    
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, salary):
        self.increment = ((salary/self.salary) -1) *100
        print(f"New increment is {self.increment}%")


e = Employee()
# print(e.salaryAfterIncrement)  #calls the getter method  
e.salaryAfterIncrement = 1500 #calls the setter method
print(e.increment)    