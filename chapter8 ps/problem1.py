def greatest_number(a , b, c):
    if (a>b) and (a>c):
        return a
    elif(b>a)and(b>c):
        return b
    else:
        return c

value = greatest_number(10, 30, 67)
print(f"the greatest number is: {value}")
