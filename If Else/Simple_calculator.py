a=int(input("Enter a number"))
b=input("Enter a Symbiol (+, -, *, /,.)")
c=int(input("Enter a number"))
if b== "+":
    print(a+c)
elif b== "-":
    print(a-c)
    print("Invalid Symbol")
elif b== "*":
    print(a*c)
elif b== "/":
    print(a/c)
elif b== ".":
    print(f"{a}.0 {c}.0")
    