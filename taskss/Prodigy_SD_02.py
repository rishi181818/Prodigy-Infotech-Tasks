import random

print("🎯 Welcome to the Number Guessing Game! 🎯")
print("Choose a difficulty level:")
print("1. Easy (1 - 50)")
print("2. Medium (1 - 100)")
print("3. Hard (1 - 500)")


while True:
    choice = input("👉 Enter choice (1/2/3): ")
    if choice == "1":
        low, high = 1, 50
        break
    elif choice == "2":
        low, high = 1, 100
        break
    elif choice == "3":
        low, high = 1, 500
        break
    else:
        print("⚠️ Invalid choice! Please enter 1, 2, or 3.")

print(f"\nI have picked a number between {low} and {high}.")
print("Your task is to guess it! 🚀\n")

secret_number = random.randint(low, high)
attempts = 0

while True:
    try:
        guess = int(input(f"👉 Enter your guess ({low}-{high}): "))
        attempts += 1

        if guess < secret_number:
            print("📉 Too low! Try again.\n")
        elif guess > secret_number:
            print("📈 Too high! Try again.\n")
        else:
            print(f"\n🎉 Congratulations! You guessed it right 🎉")
            print(f"✅ The number was {secret_number}")
            print(f"🕒 It took you {attempts} attempts to win the game.")
            break

        
        if attempts % 3 == 0:
            if secret_number % 2 == 0:
                print("💡 Hint: The secret number is EVEN.\n")
            else:
                print("💡 Hint: The secret number is ODD.\n")

            mid = (low + high) // 2
            if secret_number <= mid:
                print(f"💡 Another Hint: The number is LESS than or equal to {mid}.\n")
            else:
                print(f"💡 Another Hint: The number is GREATER than {mid}.\n")

    except ValueError:
        print("⚠️ Invalid input! Please enter a valid number.\n")
