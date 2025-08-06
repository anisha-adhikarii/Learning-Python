class Employee:
    a = 1
    @classmethod #used to access class attributes
    def show(cls):
        print(f"The value of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"

    @name.setter
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1] 

e = Employee()
e.a = 10    
e.name = "Anisha Adhikari" #calls the setter method
print(e.fname, e.lname)
e.show()
