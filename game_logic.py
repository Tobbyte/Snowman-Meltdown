# ruff: noqa: S311
"""Core game logic: guess tracking, art output."""

from random import randint

from ascii_art import STAGES
from game_config import WORDS


def play_game() -> None:
    """Start the game, orchestrate the flow."""
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    guesses_left = max(len(secret_word), len(STAGES) - 1)

    print("Welcome to Snowman Meltdown!")
    # For now, display the initial game state.
    display_game_state(mistakes, secret_word, guessed_letters)

    user_won = False

    while guesses_left > 0 and not _check_win(secret_word, guessed_letters):
        guess = _get_guess_from_user()
        print("You guessed:", guess)
        guessed_right = _check_guess(guess, guessed_letters, secret_word)
        mistakes += 0 if guessed_right else 1
        guesses_left -= 0 if guessed_right else 1
        guessed_letters.append(guess)
        display_game_state(mistakes, secret_word, guessed_letters)
        if _check_win(secret_word, guessed_letters):
            print("You win! Snowman may live until next Spring.")
            user_won = True
            break
    if not user_won:
        print("You lost and killed the Snowman.")


def _check_guess(
    guess: str,
    guessed_letters: list[str],
    secret_word: str,
) -> bool:
    return guess in secret_word and secret_word.count(
        guess,
    ) > guessed_letters.count(guess)

def _check_win(secret_word: str, guessed_letters: list[str]) -> bool:
    return set(secret_word).issubset(set(guessed_letters))

def _get_guess_from_user() -> str:
    while True:
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Input a single alphabetical character.")
            continue
        return guess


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

def _clear_lines(num_lines: int) -> None:
    # delete last num_lines lines from terminal
    for _ in range(num_lines):
        print("\033[F\033[K", end="")


def _clear_screen() -> None:
    print("\033[2J\033[H", end="")


def get_random_word() -> str:
    """Select a random word from the list."""
    return WORDS[randint(0, len(WORDS) - 1)]
