a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))
d = int(input("Enter a number: "))

if (a>b & a>c & a>d):
    print("The greatest number is: ", a)

elif(b>a & b>c & b>d):
    print("The greatest number is: ", b)

elif(c>a & c>b & c>d):
    print("The greatest number is: ", c)

else:
    print("The greatest number is: ", d)
            