import random
print("Welcome To The Double Dice Rolling Competion")
FirstDice=random.randint(1,6)
SecondDice=random.randint(1,6)
print("Dice No. Is :-", FirstDice)
print("Dice No. Is :-", SecondDice)
total=FirstDice + SecondDice
print("The Dice Have Rolled Is", total)
if total == 7:
    print(" LUCKY SEVENNNN !!!!")
elif FirstDice == 6 and SecondDice == 6:
    print("DOUBLE JACKPOTT ! ! ! ! !")
else:
    print("Better Luck Next Time")
    