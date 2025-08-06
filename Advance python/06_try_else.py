try:
    a = int(input("hey, Enter a number: "))
    print(a)

except Exception as e:
    print(e)    

else:
    print("I am inside else")

#if try block successfully run then only the code inside the else is run