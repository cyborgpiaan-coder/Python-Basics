Password="12345"
N=int(input("Enter The Password"))
Attemps=3

if N!="12345":
    print("Incorrect Password",Attemps)
    Attemps=3
    print(N)
else:
    print("Access Granted")
