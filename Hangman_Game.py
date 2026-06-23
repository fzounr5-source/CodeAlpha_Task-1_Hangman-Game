import random

def hangman_game():
    # List of 5 words for the game
    words = ["python", "code", "hangman", "laptop", "mouse"]

    # Pick a random word
    word = random.choice(words)
    word_length = len(word)

    # Create display with underscores
    display = ["_"] * word_length

    # Track guessed letters and wrong attempts
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("Welcome to Hangman Game!")
    print(f"Word has {word_length} letters. You get {max_wrong} wrong guesses.")

    # Main game loop
    while wrong_guesses < max_wrong and "_" in display:
        print("\nWord:", " ".join(display))
        print(f"Wrong guesses left: {max_wrong - wrong_guesses}")

        # Get user input
        guess = input("Enter a letter: ").lower()

        # Check if input is valid
        if len(guess)!= 1 or not guess.isalpha():
            print("Please enter a single letter only.")
            continue

        # Check if letter already guessed
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Check if guess is correct
        if guess in word:
            # Update display with correct letter
            for i in range(word_length):
                if word[i] == guess:
                    display[i] = guess
            print("Good guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    # Show final result
    if "_" not in display:
        print("\nCongratulations! You won!")
        print(f"The word was: {word}")
    else:
        print("\nGame Over! You lost.")
        print(f"The word was: {word}")

# Run the game
if __name__ == "__main__":
    hangman_game()