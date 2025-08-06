a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

try:
    result = a/b
    print(result)

except ZeroDivisionError:
    print("Enter a non-zero number")
