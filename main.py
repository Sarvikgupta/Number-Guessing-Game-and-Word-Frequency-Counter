
import random
import re
from collections import Counter
from pathlib import Path


def play_game(best_score):
    secret_number = random.randint(1, 100)
    max_attempts = 5
    attempts = 0

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100.")
    print("You have 5 attempts.")
    print("Scoring: 100 points minus 10 per wrong guess.")

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly.")
                score = max(0, 100 - (attempts - 1) * 10)
                print("Attempts used:", attempts)
                print("Your score:", score)

                if score > best_score:
                    best_score = score
                    print("New best score!")

                break

            elif guess < secret_number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    else:
        score = 0
        print("\nSorry! You ran out of attempts.")
        print("The correct number was:", secret_number)
        print("Attempts used:", attempts)
        print("Your score:", score)

    print("Best score:", best_score)
    return best_score


def word_counter():
    print("\n===== WORD FREQUENCY COUNTER =====")

    file_path = Path(__file__).with_name("sample.txt")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
        word_frequency = Counter(words)

        print("Total words:", len(words))
        print("\nWord Frequencies:")

        for word, count in word_frequency.most_common():
            print(word, ":", count)

    except FileNotFoundError:
        print("Error: sample.txt file not found.")


def main():
    best_score = 0

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Number Guessing Game")
        print("2. Word Frequency Counter")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            best_score = play_game(best_score)

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThanks for using the program!")
            print("Final best score:", best_score)
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
