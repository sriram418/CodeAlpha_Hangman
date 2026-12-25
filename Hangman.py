import random

WORDS = ["python", "coding", "server", "script", "module"]  # 5 predefined words
MAX_WRONG = 6


def play_hangman():
    secret = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("Welcome to Hangman!")
    while wrong < MAX_WRONG:
        display = " ".join(ch if ch in guessed else "_" for ch in secret)
        print(f"\nWord: {display} | Wrong guesses left: {MAX_WRONG - wrong}")

        if "_" not in display:
            print(f"You won! The word was '{secret}'.")
            return

        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single alphabet letter.")
            continue

        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.add(guess)
        if guess not in secret:
            wrong += 1
            print("Wrong guess.")

    print(f"\nGame over! The word was '{secret}'.")


if __name__ == "__main__":
    play_hangman()
