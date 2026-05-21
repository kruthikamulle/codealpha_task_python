import random
words = ["apple", "tiger", "mango", "chair", "python"]
word = random.choice(words)
guessed_letters = []
attempts = 6
print("=== Welcome to Hangman Game ===")
while attempts > 0:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word)
        break
    print("Attempts Left:", attempts)
    guess = input("Enter a letter: ").lower()
    if guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        attempts -= 1
if attempts == 0:
    print("\nGame Over! The word was:", word)