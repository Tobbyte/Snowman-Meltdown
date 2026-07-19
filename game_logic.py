# ruff: noqa: S311
"""Core game logic: guess tracking, art output."""

import time
from random import choice

from ascii_art import INTRO, STAGES
from game_config import TEXT_PADDING_LEFT, WORDS


def play_game() -> None:
    """Start the game, orchestrate the flow."""
    _clear_screen()
    print("\n\n")  # spacing

    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    guesses_left = len(STAGES) - 1
    user_won = False

    _draw_intro()

    print(TEXT_PADDING_LEFT + "Welcome to Snowman Meltdown!")

    # count the lines printed in each run for clearing
    lines_printed = 1 + display_game_state(
        mistakes,
        secret_word,
        guessed_letters,
    )

    while guesses_left > 0 and not _check_win(secret_word, guessed_letters):
        guess = _get_guess_from_user()

        guessed_right = _check_guess(
            guess,
            guessed_letters,
            secret_word,
        )

        mistakes += 1 if not guessed_right else 0
        guesses_left -= 1 if not guessed_right else 0

        guessed_letters.append(guess)

        if _check_win(secret_word, guessed_letters):
            print(
                TEXT_PADDING_LEFT
                + "You win! Snowman may live until next Spring.",
            )
            user_won = True
            break

        lines_printed = 1 + display_game_state(
            mistakes,
            secret_word,
            guessed_letters,
            lines_printed,
        )

    if not user_won:
        print(TEXT_PADDING_LEFT + "You lost and killed the Snowman.")
    if _get_ab_choice(
        TEXT_PADDING_LEFT + "Do you want to play again? (Yes) or (N)o",
        "Y",
        "N",
    ):
        play_game()


def _check_guess(
    guess: str,
    guessed_letters: list[str],
    secret_word: str,
) -> bool:
    """Check the guessed letter.

    Returns True if letter is guessed less times
    as it's appearances in the word.
    """
    return guess in secret_word and secret_word.count(
        guess,
    ) > guessed_letters.count(guess)


def _check_win(secret_word: str, guessed_letters: list[str]) -> bool:
    """Check if all letters have been guessed."""
    return set(secret_word).issubset(set(guessed_letters))


def _get_guess_from_user() -> str:
    """Get guess from user."""
    while True:
        guess = input(TEXT_PADDING_LEFT + "Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print(TEXT_PADDING_LEFT + "Input a single alphabetical character.")
            time.sleep(0.8)
            _clear_lines(2)
            continue
        return guess


def _draw_intro() -> None:
    """Draw an ascii art intro sequence."""
    print(INTRO[0])
    _ = input(
        TEXT_PADDING_LEFT + "WELCOME! Press Enter to beginn the battle! ",
    )
    _clear_lines(INTRO[0].count("\n") + 1)
    for stage in INTRO[1:5]:
        _draw_wait_clear(stage, 0.8)
    _draw_wait_clear(stage, 0.8)
    for stage in INTRO[5:9]:
        _draw_wait_clear(stage, 0.9)
    _draw_wait_clear(INTRO[9], 1.8)


def _draw_wait_clear(output: str, wait: float) -> None:
    """Print and wait and clear output."""
    print(output)
    time.sleep(wait)
    _clear_lines(output.count("\n") + 1)


def _clear_before_draw(output: str, additional_lines: int = 0) -> None:
    """Clear terminal and draw output."""
    _clear_lines(output.count("\n") + 1 + additional_lines)
    print(output)

    mistakes: int,
    secret_word: str,
    guessed_letters: list[str],
    previous_printed_lines: int = 0,
) -> int:
    """Display the snowman stage for the current number of mistakes."""
    # Build a display version of the secret word.
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    output = (
        f"{STAGES[mistakes]}\n" + TEXT_PADDING_LEFT + f"Word: {display_word}\n"
    )
    if previous_printed_lines:
        _clear_lines(previous_printed_lines)
    print(output)
    return output.count("\n") + 1


def _clear_lines(num_lines: int) -> None:
    """Delete last num_lines lines from output."""
    for _ in range(num_lines):
        print("\033[F\033[K", end="")


def _clear_screen() -> None:
    print("\033[2J\033[H", end="")


def get_random_word() -> str:
    """Select a random word from the list."""
    return choice(WORDS)


def _get_ab_choice(prompt: str, opt_a: str, opt_b: str) -> bool:
    """Ask user to choose between opt_a and opt_b.

    Returns True for opt_a,
    returns False for opt_b.
    """
    while True:
        choice = input(prompt).strip()
        if choice not in (opt_a, opt_b):
            print(TEXT_PADDING_LEFT + f'Choose "{opt_a}" or "{opt_b}": ')
        else:
            break

    return choice == opt_a
