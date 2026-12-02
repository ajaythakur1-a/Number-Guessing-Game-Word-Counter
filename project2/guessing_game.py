
import random

def play_game():
    print("\n================================")
    print("       NUMBER GUESSING GAME")
    print("================================")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    score = 100

    print("I have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it!")
    
    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly!")
                print("Attempts used:", attempts)
                print("Your final score:", score)
                break

            elif guess < secret_number:
                print("Too Low! Try a bigger number.")

            else:
                print("Too High! Try a smaller number.")

            score -= 10
            print("Attempts remaining:", max_attempts - attempts)
            print("Current score:", max(0, score))

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    else:
        print("\nGame Over!")
        print("The correct number was:", secret_number)
        print("Your final score: 0")


def main():
    while True:
        play_game()

        again = input("\nPlay again? (yes/no): ").lower()

        if again not in ["yes", "y"]:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
