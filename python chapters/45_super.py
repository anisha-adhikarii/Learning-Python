class Employee:
    def __init__(self):
        print("Employee Constructor")
    a= 1
    
class programmer(Employee):
    def __init__(self):
        print("Programmer Constructor")
    b = 2
    
class Manager(programmer):
    def __init__(self):
        super().__init__()
        print("Manager Constructor")
    c = 3
   

# o = Employee()
# print(o.a) 

# o = programmer()
# print(o.a, o.b)

o = Manager()
print(o.c)