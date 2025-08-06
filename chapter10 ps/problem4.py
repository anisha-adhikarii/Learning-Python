class Calculator:
    def __init__(self, num):
        self.num = num

    def square(self):
        print(f"The square is: {self.num*self.num}")
    
    def cube(self):
        print(f"The cube is: {self.num*self.num*self.num}")
    
    def squareRoot(self):
        print(f"The square root is: {self.num**0.5}")

    @staticmethod
    def hello():
        print("hello there!")    

num = int(input("Enter a number: "))
calc = Calculator(num) 
calc.hello()
calc.square()
calc.cube()
calc.squareRoot()      