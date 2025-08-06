class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, num):
        print("Let's add")
        return self.n + num.n   

n = Number(9)
m = Number(6)
print(n+m)

#without __add__ method, it will give error
#TypeError: unsupported operand type(s) for +: 'Number' and 'Number'
