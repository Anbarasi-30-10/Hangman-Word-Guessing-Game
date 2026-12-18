import random

word_levels = {
    "easy": ["apple", "grape", "mango", "chair"],
    "medium": ["python", "internet", "college", "science"],
    "hard": ["programming", "technology", "artificial", "developer"]
}

print("=" * 40)
print("       HANGMAN WORD GUESSING GAME")
print("=" * 40)

score = 0

while True:

    print("\nSelect Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter your choice: ")

    if choice == "1":
        level = "easy"
    elif choice == "2":
        level = "medium"
    elif choice == "3":
        level = "hard"
    else:
        print("Invalid choice!")
        continue

    word = random.choice(word_levels[level])
    guessed = []
    attempts = 6
    correct = 0
    wrong = 0

    while attempts > 0:

        display = " ".join(
            letter if letter in guessed else "_"
            for letter in word
        )

        print("\nWord:", display)
        print("Attempts left:", attempts)
        print("Score:", score)

        if all(letter in guessed for letter in word):
            print("\nCongratulations! You won!")
            score += 10
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter one English letter!")
            continue

        if guess in guessed:
            print("Already guessed!")
            continue

        guessed.append(guess)

        if guess in word:
            print("Correct guess!")
            correct += 1
        else:
            print("Wrong guess!")
            wrong += 1
            attempts -= 1

    if attempts == 0:
        print("\nGame Over!")
        print("Correct word:", word)

    print("\nCorrect guesses:", correct)
    print("Wrong guesses:", wrong)
    print("Total score:", score)

    again = input("\nPlay Again? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for playing!")
        print("Final Score:", score)
        break