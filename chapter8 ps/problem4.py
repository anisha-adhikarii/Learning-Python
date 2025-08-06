def sum(n):
    if n == 0:
        return 0
    elif n==1:
        return 1
    else:
        return n + (n-1)
    
value = sum(23)  
print(f"The sum of the first n natural numbers is: {value}")  