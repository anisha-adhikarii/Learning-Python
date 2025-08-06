class Animals:
    pass

class Pets(Animals):
    pass

class Dog(Pets):
    def bark(self):
        print('Woof woof')

d = Dog()
d.bark()        