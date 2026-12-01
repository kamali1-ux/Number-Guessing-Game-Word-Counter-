
import random
import string
from collections import Counter


# NUMBER GUESSING GAME
def number_guessing_game(best_score):

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    score = 100
    won = False

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100")
    print("You have 10 attempts!")

    while attempts < max_attempts:

        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! Correct guess!")
                print("Attempts:", attempts)
                print("Your score:", score)

                won = True

                if score > best_score:
                    best_score = score

                break

            elif guess < secret_number:
                print("Too Low!")

            else:
                print("Too High!")

            score -= 10

        except ValueError:
            print("Invalid input! Enter a whole number.")

    if not won:
        print("\nGame Over!")
        print("Secret number:", secret_number)
        print("Your score: 0")

    print("Best Score:", best_score)

    return best_score


# WORD COUNTER
def word_counter():

    try:
        with open("sample.txt", "r", encoding="utf-8") as file:
            text = file.read()

        text = text.lower()
        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        words = text.split()
        word_count = Counter(words)

        print("\n===== WORD COUNTER =====")
        print("Total Words:", len(words))
        print("Unique Words:", len(word_count))

        print("\nTop 10 Most Frequent Words:")

        for word, count in word_count.most_common(10):
            print(word, ":", count)

    except FileNotFoundError:
        print("sample.txt file not found!")


# MAIN MENU
def main():

    best_score = 0

    while True:

        print("\n===== MAIN MENU =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in File")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            best_score = number_guessing_game(best_score)

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThank you for using the program!")
            print("Final Best Score:", best_score)
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
