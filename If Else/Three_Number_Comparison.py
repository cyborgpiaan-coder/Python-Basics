n=int(input("Enter a number: "))
m=int(input("Enter a nummber: "))
b=int(input("Enter a number: "))
if b>m and b>n:
    print("Number 3 is the largest number")
elif m>b and m>n:
    print("Number 2 is the largest number")
elif b==m and b>n:
    print("Number 3 and 2 are both largest")
elif n==m and n>m:
    print ("number 1 & 2 are largest numbers")
else:
    print("Number 1 is the largest number")