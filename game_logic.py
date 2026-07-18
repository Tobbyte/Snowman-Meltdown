# ruff: noqa: S311
"""Core game logic: guess tracking, art output."""

from random import randint

from ascii_art import STAGES
from game_config import WORDS
from game_logic import display_game_state, get_random_word


def play_game() -> None:
    """Start the game, orchestrate the flow."""
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0

    print("Welcome to Snowman Meltdown!")
    # For now, display the initial game state.
    display_game_state(mistakes, secret_word, guessed_letters)

    # Prompt user for one guess (logic to be enhanced later)
    guess = input("Guess a letter: ").lower()
    print("You guessed:", guess)


def display_game_state(
    mistakes: int,
    secret_word: str,
    guessed_letters: list[str],
) -> None:
    """Display the snowman stage for the current number of mistakes."""
    print(STAGES[mistakes])

    # Build a display version of the secret word.
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word: ", display_word)
    print("\n")


def get_random_word() -> str:
    """Select a random word from the list."""
    return WORDS[randint(0, len(WORDS) - 1)]
