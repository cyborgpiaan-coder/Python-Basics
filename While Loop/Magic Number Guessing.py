import random  # Import random module

magic_number = random.randint(1, 10)  # Generate a random number between 1 and 10
chances = 5  # Set the number of chances

while chances > 0:
    guess = int(input(f"Guess the magic number (1-10). You have {chances} chances left: "))

    if guess == magic_number:
        print("🎉 Correct! You guessed the magic number!")
        break  # Exit the loop if guessed correctly
    elif guess > magic_number:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")

    chances -= 1  # Decrease chances

if chances == 0:
    print(f"Game over! The magic number was: {magic_number}")
