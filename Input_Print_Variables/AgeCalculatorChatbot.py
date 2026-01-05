x = input("What is your name? ")
y = int(input("What year were you born? ")) 
a = int(input("In which month were you born? "))  
z = input("What is your school grade? ")
r = input("What is your favorite food? ")
s = 2025 - y  
t = 0 if a < 4 else -1 
print(f"Hello, {x}! You are {s + t} years old, in grade {z},and you like to eat {r}.")
