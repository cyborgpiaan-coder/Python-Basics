A = int(input("Enter a number: "))

if A <= 1:
    print(f"{A} is not a prime number")
else:
    is_prime = True
    for i in range(2, int(A ** 0.5) + 1):
        if A % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{A} is a prime number")
    else:
        print(f"{A} is not a prime number")
