print("Welcome To Phython Quiz There Will Be 3 Options And You Have To Choose 1 Of Them")
Score=0
Question=["Q1,What Is Extension For Phython File?","Q2 Which Of The Following Is A Correct Variable Name?","Q3 Which Is The Operator Used To Assign A Value?","Q4 Which Of The Following Is Used To Take Answer From The Users?"] 
Options=[["A.py","B .exe","C .pi"],["A 100Qs","B 5Hello1","C Hello"],["A = ","B == ", "C <="],["A. print()","B range()","C input()"]]
Correct_Option=["A","C","A","C"]
for i in range(len(Question)):
    print(Question[i])
    for j in Options[i]:\
    print(j)
    User_Answer=input("Your Answer A B Or C?")
    if User_Answer==Correct_Option[i]:
        print("Correct Answer")
        Score+=1
    else:
        print("Incorrect Answer")
print("Your Final Score Is",Score)
if Score ==4:
    print("1st Place")
elif Score == 3:
    print("2nd Place")
elif Score == 2:
    print("3rd Place")
else:
    print("You Lost Better Luck Next Time")