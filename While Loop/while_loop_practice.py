import random
x=random.randint(1,10)
n= input("Want To Play Or No: ")
if n == "Play":
   z= int(input("Guess A Number 1 To 10: "))
   while z == x:
    print(" You Won")
    if z!=x:
      print("Better Luck Next Time") 
else:
   print("Tell Me When You Want To Play Again")