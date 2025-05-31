import random

def perfect_guess():
    # Generate a random number between 1 and 100
    target_number = random.randint(1, 100)
    guess_count = 0
    
    print("Welcome to The Perfect Guess!")
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?")
    
    while True:
        try:
            # Get user's guess
            user_guess = int(input("\nEnter your guess: "))
            guess_count += 1
            
            # Check the guess
            if user_guess > target_number:
                print("Lower number please")
            elif user_guess < target_number:
                print("Higher number please")
            else:
                # Correct guess!
                print(f"\nCongratulations! You guessed it!")
                print(f"The number was {target_number}")
                print(f"You got it in {guess_count} guesses!")
                break
                
        except ValueError:
            print("Please enter a valid number!")

# Run the game
if __name__ == "__main__":
    perfect_guess()