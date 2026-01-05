while True :
    print("Welcome To Riaan Calculator")
    Choice=input("Press 1 for addition, Press 2 For subtraction, Press 3 For Multiplication, Press 4 For Division,Press 5 To Exit TheLoop:")
    if  Choice == "5":
        print("Thank You For Using My Service")
        break
    a=float(input("Enter The First Number: "))
    b =float(input("Enter The Second Number: "))
    if Choice == 1:
        print(a ,"Added By",b,"=",a+ b)
    elif Choice == 2:
        print(a,"Subtracted By",b,"=",a-b)
    elif Choice == 3:
        print(a,"Multiplied By",b,"=", a*b)
    else:
        print(a,"Divided By",b,"=",a/b)















