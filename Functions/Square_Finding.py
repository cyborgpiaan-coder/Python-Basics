# Program to find the square of a number

def find_square(number):
    return number ** 2

# Input from the user
num = float(input("Enter a number to find its square: "))

# Calculate and display the square
square = find_square(num)
print(f"The square of {num} is {square}")