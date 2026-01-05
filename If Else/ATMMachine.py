setpin = int(input("Set Your PIN: "))
pin=int(input("Enter Your PIN"))
if pin  == setpin:
    print("PIN is correct, access granted.")
elif len(str(pin)) == 4:
    print("PIN is correct, access granted.")
elif len(str(pin))>= 4 or len(str(pin)) <= 4:
    print("Invalid PIN, access denied.")
else:
    print("Invalid PIN, access denied.")
cash=int(input("Enter the amount you want to withdraw:"))
print("Wait The Amount is being processed") 
print("Collect Your Cash ")
print(f"The Amount has been successfully withdrawn: INR {cash}")
print("Thank You for using our ATM Machines")