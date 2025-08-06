import random

random_number = random.randint(1, 100)
a = -1  
guesses = 1
while (a != random_number):
    a = int(input("Guess number between 1 and 100: "))

    if(a < random_number):
        print("Higher number please") 
        guesses = guesses + 1 
    elif(a > random_number):
        print("Lower number please") 
        guesses = guesses + 1     

print(f"You have guessed the number {random_number} in {guesses} attempt")