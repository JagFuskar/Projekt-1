
'''
Guessgame.PY:
Gissa tal spel med 7 försök

__author__  = "Didi Sandström"
__version__ = "2.0.0"
__email__   = "diditimaogui.sandstrom@elev.ga.dbgy.se"
'''

import random
game = False
play_choice = str(input("Do you want to play? y/n"))
if play_choice == "y":
    print("Initiating new game")
    game = True
elif play_choice == "n":
    print("Stopping game")
    game = False

while game == True:
    answer = random.randint(1,100)
    tries = 0
    for x in range(7):
        guess = int(input("Guess a number"))
        tries = tries + 1
        if guess == answer:
            print("CONGRATS YOU WON")
            break
        elif guess == 0:
            print("ANSWER IS:", answer)
        elif guess > answer:
            print("The number is lower")
        elif guess < answer:
            print("The number is higher")
    print("Game over")
    print("Score:", tries,"/ 7")
    continue_1 = str(input("Do you want to continue? y/n"))
    if continue_1 == "y":
        print("Initiating new game")
        game = True
        continue
    if continue_1 == "n":
        print("Stopping game")
        game = False