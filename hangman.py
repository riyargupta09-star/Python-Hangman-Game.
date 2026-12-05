"""Simple text-based Hangman game."""

import random
from typing import Optional

WORDS = ["apple", "python", "planet", "guitar", "horizon"]
MAX_WRONG_GUESSES = 6


def format_word_progress(secret_word: str, guessed_letters: list[str]) -> str:
    """Return the secret word with unguessed letters masked as underscores."""
    display_letters: list[str] = []
    for letter in secret_word:
        if letter in guessed_letters:
            display_letters.append(letter)
        else:
            display_letters.append("_")
    return " ".join(display_letters)


def get_valid_guess(guessed_letters: list[str]) -> Optional[str]:
    """Prompt until the player enters a new single letter, or return None on interrupt."""
    while True:
        try:
            guess = input("Guess a letter: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGame interrupted.")
            return None

        if len(guess) != 1 or not (guess.isascii() and guess.isalpha()):
            print("Please enter a single letter (a-z).")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
        else:
            return guess


def play_hangman(
    words: list[str] = WORDS,
    max_wrong_guesses: int = MAX_WRONG_GUESSES,
) -> bool:
    """Run one round of Hangman and return True if the player wins."""
    if not words:
        raise ValueError("Word list must not be empty.")

    secret_word = random.choice(words).lower()
    guessed_letters: list[str] = []
    wrong_guesses = 0

    print("=== Welcome to Hangman ===")
    print(
        f"Guess the word one letter at a time. "
        f"You have {max_wrong_guesses} wrong guesses allowed."
    )

    while wrong_guesses < max_wrong_guesses:
        progress = format_word_progress(secret_word, guessed_letters)
        print(f"\nWord: {progress}")

        if "_" not in progress:
            print(f"Congratulations! You guessed the word: {secret_word}")
            return True

        print(f"Incorrect guesses left: {max_wrong_guesses - wrong_guesses}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(guessed_letters)}")

        guess = get_valid_guess(guessed_letters)
        if guess is None:
            return False

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(f"\nGame over! You ran out of guesses. The word was: {secret_word}")
    return False


if __name__ == "__main__":
    play_hangman()
