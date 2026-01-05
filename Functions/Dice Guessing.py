import random
print("Welcome To The The Number To The Dice Rolling Game")
Dice = random.randint(1,6)
User_Input =int(input("Now Guess Any Number From 1 to 6: "))
if User_Input == Dice:
    print("You Won Corect Answer")
elif User_Input > 6 :
    print("INVALID INPUT")
else :
    print("INCORRECT ANSWER TRY AGAIN")