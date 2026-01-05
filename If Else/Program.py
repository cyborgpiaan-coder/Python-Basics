game = input("Which game do you want to play: Press '1' for Car Game '2' for Chess: ")
if game == '1':
    print("You selected Car Game!")
    print()
    level = input("What is your level: Select from 1 - 3: ")
    if level == '1':
        print(f"You selected level {level} so you are Beginner in Car Game")
    elif level == '2':
        print(f"You selected level {level} so you are Intermediater in Car Game")
    elif level == '3':
        print(f"You selected level {level} so you are Expert")
if game=='2':
    print("You selected chess!")
    print()
    Chess_Skills=input("What is your skill level: Select from 1 - 3: ")
    if Chess_Skills ==1:
        print('''You are begingener lvel in chess because you Chess skkill level is {Chess_Skills}''')
    elif Chess_Skills ==2:
        print('''You are are intemediate in chess because your skill level is {Chess_Skills}''')
    elif Chess_Skills ==3:
        print('You are expert in chess because your skill level is {Chess_Skills}')
           
        