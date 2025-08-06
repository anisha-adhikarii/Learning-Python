class Employee:
    a = 1
    @classmethod #used to access class attributes
    def show(cls):
        print(f"The value of a is {cls.a}")

e = Employee()
e.a = 10
e.show()
