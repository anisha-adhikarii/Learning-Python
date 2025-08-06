import random
def game():
    print("You are playing a game: ")
    score = random.randint(0, 100)
    
    #Fetch the Hi_score
    with open("Hi_score.txt") as f:
        Hi_score = f.read()
        if(Hi_score!= ""):
            Hi_score = int(Hi_score)
        else:
            Hi_score = 0  

    print("Your score is: ", score)
    if (score > Hi_score):
        #write this hi score to the file
        with open("Hi_score.txt", "w") as f:
            f.write(str(score))
    return score


game() 


