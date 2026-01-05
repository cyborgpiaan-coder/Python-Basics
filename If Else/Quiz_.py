score=0
answer1=input("What is 1+4")
answer1=="5"
if answer1 =="5":
   print("Correct")
   score += 1
else:
    print("Incorrect")
answer2=input(''' What is 1921 + 9''')
if answer2 == "1930" :
    print("Correct")
    score += 1
else:
    print('incorrect')
answer3=input ("Whats 1000 - 999")
if answer3 == "1" :
    print("Correct")
    score +=1
else:
    print("Incorrect")
print("Your score is ",score," out of 3 user.")