password = "1234"

for i in range(3):
    user_input = input("Enter password: ")
    if user_input == password:
        print("✅ Phone Unlocked!")
        break
    else:
        print("❌ Wrong password, try again.")
else:
    print("🔒 Phone Locked! Too many wrong attempts.")