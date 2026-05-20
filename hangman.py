import random

words = {
    "Animals": ["tiger", "elephant", "giraffe"],
    "Fruits": ["apple", "banana", "orange"],
    "Programming": ["python", "java", "coding"]
}

score = 0

def play_game():

    global score

    category = random.choice(list(words.keys()))
    word = random.choice(words[category])

    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("\n====== HANGMAN GAME ======")
    print("Category:", category)

    while wrong_guesses < max_wrong:

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)

        if "_" not in display_word:
            print("🎉 You Won!")
            score += 10
            print("Score:", score)
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet!")
            continue

        if guess in guessed_letters:
            print("Already guessed!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
        else:
            print("Wrong!")
            wrong_guesses += 1

        print("Remaining chances:", max_wrong - wrong_guesses)

    else:
        print("\n💀 You Lost!")
        print("Word was:", word)

while True:

    play_game()

    choice = input("\nPlay Again? (yes/no): ").lower()

    if choice != "yes":
        print("Final Score:", score)
        print("Thanks for playing!")
        break