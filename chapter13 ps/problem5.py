from functools import reduce

l = [2, 5, 3, 35, 70, 46, 30]

def max(a, b):
    if (a>b):
        return a
    return b

print(reduce(max, l))            
        
 