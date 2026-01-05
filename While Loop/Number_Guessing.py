import random
x=random.randint
n=int(input("Guess A Number: "))
while x !=n:
    print("Try Again")
    n=int(input("Guess A Number: "))
print("Well Done Correct Answer")