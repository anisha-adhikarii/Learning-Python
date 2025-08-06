class Employee:
    a= 1
    
class programmer(Employee):
    b = 2
    
class Manager(programmer):
    c = 3
   

o = Employee()
print(o.a) #prints the a attribute
# print(o.b) #raises an error as b is not an attribute of Employee class

o = programmer()
print(o.a, o.b) #prints the a attribute

o = Manager()
print(o.a, o.b, o.c) #prints the a and b attributes      