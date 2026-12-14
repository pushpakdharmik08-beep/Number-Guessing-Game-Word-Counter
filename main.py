import random

def number_guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 20)
    attempts = 0

    while True:

        try:
            guess = int(input("Guess a number (1-20): "))

            if guess < 1 or guess > 20:
                print("Enter a number between 1 and 20!")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too Low! Try Again.")

            elif guess > secret_number:
                print("Too High! Try Again.")

            else:
                print("\nCongratulations! You Won!")
                print("Total Attempts:", attempts)
                break

        except ValueError:
            print("Please enter a valid number!")

def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter file name: ")

    try:

        with open(filename, "r") as file:

            content = file.read()

            words = content.split()

            total_words = len(words)
            total_characters = len(content)
            total_lines = len(content.splitlines())

            print("\n===== FILE ANALYSIS =====")

            print("Total Words:", total_words)
            print("Total Characters:", total_characters)
            print("Total Lines:", total_lines)

    except FileNotFoundError:
        print("File not found!")

    except PermissionError:
        print("You don't have permission to read this file!")

while True:

    print("\n===== MAIN MENU =====")

    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        number_guessing_game()

    elif choice == "2":

        word_counter()

    elif choice == "3":

        print("Thank you for using this program!")
        break

    else:

        print("Invalid Choice! Please try again.")
