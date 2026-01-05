import random
import time
score = 0  # Track correct answers
times = []  # List to store time taken for each question

start_time = time.time()  # Start overall timer

for _ in range(10):  # Loop for 10 questions
    operation = random.choice(["+", "-", "*"])  # Randomly select operation

    if operation == "*":
        num1 = random.randint(10, 99)  # Two-digit number
        num2 = random.randint(1, 14)   # One-digit number
    else:
        num1 = random.randint(10, 99)  # Two-digit number
        num2 = random.randint(10, 99)  # Two-digit number

    # Compute the correct answer
    if operation == "+":
        correct_answer = num1 + num2
    elif operation == "-":
        correct_answer = num1 - num2
    elif operation == "*":
        correct_answer = num1 * num2

    # Start timer for the question
    question_start = time.time()

    # Ask the user the question
    user_answer = int(input(f"What is {num1} {operation} {num2}? "))

    # Stop timer for the question
    question_end = time.time()
    time_taken = round(question_end - question_start, 2)
    times.append(time_taken)

    # Check if the answer is correct
    if user_answer == correct_answer:
        print(f"✅ Correct! Well done! (Time taken: {time_taken} sec)")
        score += 1
    else:
        print(f"❌ Oops! The correct answer is {correct_answer}. (Time taken: {time_taken} sec)")

end_time = time.time()  # Stop overall timer
total_time = round(end_time - start_time, 2)  # Calculate total time
longest_time = max(times)  # Longest time taken for a question
shortest_time = min(times)  # Shortest time taken for a question

# Display results
print(f"\nQuiz Over! You got {score} out of 10 correct. 🎉")
print(f"Total time taken: {total_time} seconds ⏳")
print(f"Longest time taken for a question: {longest_time} seconds 🕰️")
print(f"Shortest time taken for a question: {shortest_time} seconds ⏱️")
