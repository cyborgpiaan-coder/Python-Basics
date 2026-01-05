import random
import time

def iq_test():
    print("🧠 Welcome to the Quick IQ Math Test!")
    print("You will be asked 40 multiplication questions.")
    print("Try to answer as quickly and accurately as possible.\n")

    score = 0  # Correct answers counter
    total_questions = 40
    start_time = time.time()  # Start timer

    for i in range(1, total_questions + 1):
        num1 = random.randint(10, 50)   # Two-digit number
        num2 = random.randint(2, 14)    # Number between 2 and 14
        correct_answer = num1 * num2

        try:
            user_input = input(f"Q{i}: What is {num1} × {num2}? ")
            user_answer = int(user_input)

            if user_answer == correct_answer:
                print("✅ Correct!\n")
                score += 1
            else:
                print(f"❌ Incorrect. The correct answer is {correct_answer}.\n")

        except ValueError:
            print(f"⚠️ Invalid input. The correct answer was {correct_answer}.\n")

    end_time = time.time()
    total_time = round(end_time - start_time, 2)

    print("🎓 Test Completed!")
    print(f"✅ Correct Answers: {score}/{total_questions}")
    print(f"⏳ Total Time: {total_time} seconds")

    # Optional: Add a basic rating based on performance
    if score >= 36:
        print("🧠 Genius-level performance!")
    elif score >= 30:
        print("👏 Great job! High intelligence.")
    elif score >= 20:
        print("👍 Decent effort. Room to improve.")
    else:
        print("💡 Keep practicing! You can do better.")

# Run the test
if __name__ == "__main__":
    iq_test()
