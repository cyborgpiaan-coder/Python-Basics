fruits = []
while True:
    fruit = input("Enter fruit (or type 'skip' to skip and 'break' to stop loop): ")
    if fruit == "skip":
        continue
    elif fruit=="break":
        print("You have entered",fruits)
        break
    fruits.append(fruit)    
#Give skip to skip and break to break