try:
    a = int(input("hey, Enter a number: "))
    print(a)

except ValueError as v: ##Error Handling
    print("Heyy")
    print(v)

except Exception as e:
    print(e)    

print("Thank you")


