import random

def game():
    print("playing game..")
    score=random.randint(1,61)

    with open("hiscore.txt") as f:
        highscore=f.read()
        if(highscore!=""):
            highscore=int(highscore)
        else:
            highscore=0

    print(f"your score {score}")

    if(score>highscore):
        with open("hiscore.txt","w") as f:
            f.write(str(score))

    return score

game()