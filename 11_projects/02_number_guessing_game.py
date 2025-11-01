import random

print("🎮 Welcome to Number Guessing Game!")
secret_number = random.randint(1, 10)
attempts = 0

while True:
    
    guess = int(input("Enter your guess (1 to 10): "))
    
    attempts += 1
    
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess < secret_number:
        print("Too high! Try again.")
    else:
        print(f"🎉 Correct! You guessed it in {attempts} tries.")
        break 
        
    
# 💡 How it works:

# The program chooses a random number from 1 to 10.

# You enter your guess.

# It tells you if your guess is too low, too high, or correct.

# When you guess correctly, it shows how many attempts you took.