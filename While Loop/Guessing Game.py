# Guessing Game
import random
comp = random.randint(1, 50)  
chances = 0
while chances < 5:
    plyr = int(input("Enter your number: "))  
    if plyr == comp:
        print("Congratulations! You guessed the correct number.")
        break  
    elif plyr < comp:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    chances += 1  
if chances == 5 and plyr != comp:
    print(f"Sorry, you've used all your chances. The correct number was {comp}.")
