import random
import time
score = 0  # Track correct answers
start_time = time.time()  # Start overall timer
for _ in range(10):  # Loop for 10 questions
    num1 = random.randint(10, 99)  # Two-digit number
    num2 = random.randint(1, 14)   # Number between 2 and 14
    # Compute the correct answer
    correct_answer = num1 * num2
    # Ask the user the question
    user_answer = int(input(f"What is {num1} × {num2}? "))
    # Check if the answer is correct
    if user_answer == correct_answer:
        print("✅ Correct! Well done!")
        score += 1
    else:
        print(f"❌ Oops! The correct answer is {correct_answer}.")
end_time = time.time()  # Stop overall timer
total_time = round(end_time - start_time, 2)  # Calculate total time
# Display results
print(f"\nQuiz Over! You got {score} out of 10 correct. 🎉")
print(f"Total time taken: {total_time} seconds ⏳")
