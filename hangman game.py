import random

words = ["python", "computer", "developer", "internship", "programming"]

secret_word = random.choice(words)

display = []

for letter in secret_word:
    display.append("_")

lives = 6

print("Welcome to Hangman!")

while lives > 0 and "_" in display:

    print("\n" + " ".join(display))

    guess = input("Guess a letter: ").lower()

    if guess in secret_word:

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        lives -= 1
        print("Wrong guess!")
        print("Lives left:", lives)

if "_" not in display:
    print("\nCongratulations! You Won!")
    print("Word:", secret_word)

else:
    print("\nGame Over!")
    print("The word was:", secret_word)