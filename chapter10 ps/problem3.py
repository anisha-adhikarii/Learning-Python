class Demo:
    a = 3

object = Demo()
print(object.a) #print class attribute because instance attribute is not present

object.a = 0 #instance attribute is created
print(object.a) #print instance attribute
print(Demo.a) #print class attribute
