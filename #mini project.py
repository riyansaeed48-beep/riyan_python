#mini project.py
#guess the number(Game)

import random

Target = random.randint(1,100)

while True:
    userchoice = input("Guess the target or Quit(Q) :")
    if(userchoice == "Q"):
        break
    userchoice = int(userchoice)

    if(userchoice == Target):
        print("success : correct guess!!")
        break

    elif(userchoice < Target):
        print("your no was too small take a bigger guess!")
    
    else:
        print("your no was too big take a smaller guess!")


print("-------GAME OVER-------")