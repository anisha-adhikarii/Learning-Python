a = int(input("Enter your age: "))

#If statement 1
if(a%2 == 0):
    print("a is an even number")
#end of if statement 1

#If statement 2
if(a>=18):
    print("You are adult")

elif(a<0):
    print("you are entering invalid age")

elif(a==0):
    print("You are entering 0")
else:
    print("You are a minor")
#end of if statement 2

print("End of program")    