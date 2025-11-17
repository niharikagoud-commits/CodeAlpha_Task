import random

# List of 5 predefined words
words = ["apple", "mango", "chair", "phone", "river"]

# Choose a random word
secret_word = random.choice(words)
guessed_word = ["_"] * len(secret_word)

attempts = 6  # Limit incorrect guesses

print(" Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have 6 incorrect guesses.\n")

while attempts > 0:
    print("Word:", " ".join(guessed_word))
    print("Incorrect guesses left:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.\n")
        continue

    if guess in secret_word:
        print(" Good guess!\n")
        # Reveal all positions of that letter
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong guess!\n")
        attempts -= 1

    # Check if word is fully guessed
    if "_" not in guessed_word:
        print("Congratulations! You guessed the word:", secret_word)
        break

# If player runs out of attempts
if attempts == 0:
    print(" Game Over! The word was:", secret_word)