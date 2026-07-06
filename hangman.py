import random

# List of predefined words
words = ["apple", "banana", "tiger", "laptop", "school"]

# Randomly choose a word
word = random.choice(words)

# Create blanks for the word
guessed_word = ["_"] * len(word)

# Variables
wrong_guesses = 0
max_wrong = 6
guessed_letters = []

print("Welcome to Hangman Game!")

# Game loop
while wrong_guesses < max_wrong and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", guessed_letters)

    # Take input
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed this letter!")

    else:
        guessed_letters.append(guess)

        # Check if letter is in word
        if guess in word:
            print("Correct guess!")

            # Reveal the letter in the word
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            print("Wrong guess!")
            wrong_guesses += 1

# Final result
if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)