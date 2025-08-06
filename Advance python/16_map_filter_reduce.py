#map example
l = [1, 2 ,3, 4, 5]

square = lambda n: n * n
sqlist = list(map(square, l))   
print(sqlist)

#filter example
def even(n):
    if(n%2==0):
        return True
    return False

only_even = filter(even, l)
print(list(only_even))

#reduce example
from functools import reduce
def sum(a, b):
    return a+b

mul = lambda x,y: x*y
print(reduce(sum, l))
print(reduce(mul, l))



