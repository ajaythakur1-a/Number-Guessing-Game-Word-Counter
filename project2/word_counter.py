
from collections import Counter
import string

def word_counter():

    print("\n================================")
    print("       WORD COUNTER TOOL")
    print("================================")

    filename = input("Enter text file name (sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        # Count total characters
        total_characters = len(text)

        # Count total lines
        total_lines = len(text.splitlines())

        # Convert text to lowercase
        text = text.lower()

        # Remove punctuation
        for symbol in string.punctuation:
            text = text.replace(symbol, " ")

        # Split text into words
        words = text.split()

        # Count total words
        total_words = len(words)

        # Calculate word frequency
        word_frequency = Counter(words)

        # Display results
        print("\n--------- ANALYSIS RESULT ---------")

        print("Total Characters:", total_characters)
        print("Total Lines:", total_lines)
        print("Total Words:", total_words)
        print("Unique Words:", len(word_frequency))

        print("\n--------- WORD FREQUENCY ---------")

        for word, count in word_frequency.most_common():
            print(word, ":", count)

        print("\n--------- TOP 3 WORDS ---------")

        for word, count in word_frequency.most_common(3):
            print(word, ":", count, "times")

    except FileNotFoundError:
        print("Error! File not found. Please check the file name.")

    except PermissionError:
        print("Error! You do not have permission to read this file.")


def main():
    while True:
        word_counter()

        again = input("\nAnalyze another file? (yes/no): ").lower()

        if again not in ["yes", "y"]:
            print("Thank you for using Word Counter!")
            break


if __name__ == "__main__":
    main()
