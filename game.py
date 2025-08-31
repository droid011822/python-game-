import random

def display_instructions():
    print("\n--- Welcome to the Number Guessing Game! ---")
    print("The computer will choose a number between 1 and 100.")
    print("Your task is to guess it!")
    print("Hints: You will get 'Too High' or 'Too Low' after each guess.")
    print("The game will tell you how many attempts you took once you win.\n")

def get_random_number():
    return random.randint(1, 100)

def get_user_guess():
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("⚠ Please enter a number between 1 and 100.")
        except ValueError:
            print("⚠ Invalid input! Please enter a valid number.")

def play_game():
    number_to_guess = get_random_number()
    attempts = 0

    while True:
        guess = get_user_guess()
        attempts += 1

        if guess < number_to_guess:
            print("👉 Too Low! Try again.")
        elif guess > number_to_guess:
            print("👆 Too High! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.\n")
            return attempts

def main_menu():
    high_score = None
    while True:
        print("===== MAIN MENU =====")
        print("1. Play Game")
        print("2. View High Score")
        print("3. Exit")
        
        choice = input("Choose an option: ")

        if choice == "1":
            display_instructions()
            attempts = play_game()
            
            if high_score is None or attempts < high_score:
                high_score = attempts
                print(f" New High Score: {high_score} attempts!\n")
        
        elif choice == "2":
            if high_score is None:
                print(" No games played yet. Play a game first!\n")
            else:
                print(f" Current High Score: {high_score} attempts.\n")
        
        elif choice == "3":
            print("Thanks for playing! Goodbye.")
            break
        else:
            print("⚠ Invalid choice. Please select from 1, 2, or 3.\n")


# Run the game
if __name__== "__main__":
    main_menu()
