# ruff: noqa: S311
"""Core game logic: guess tracking, art output.

Version 1.0. <- submitted

 ~ Made with ❤️ and without ai or code completion (except intelliSense) ~
"""

from random import choice

from ascii_art import STAGES
from game_config import (
    GUESS_PROMPT,
    INVALID_INPUT_MESSAGE,
    LOOSE_MESSAGE,
    PLAY_AGAIN_MESSAGE,
    TEXT_PADDING_LEFT,
    WELCOME_MESSAGE,
    WIN_MESSAGE,
    WORD_DISPLAY_OUTPUT,
    WORDS,
)
from helpers import (
    clear_before_draw,
    clear_screen,
    draw_wait_clear,
    get_ab_choice,
)


def play_game() -> None:
    """Start the game, orchestrate the flow."""
    clear_screen()
    print("\n\n")  # spacing

    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    guesses_left = len(STAGES) - 1
    user_won = False

    print(TEXT_PADDING_LEFT + WELCOME_MESSAGE)

    render_output = _get_render_output(
        mistakes,
        secret_word,
        guessed_letters,
    )
    clear_before_draw("\n\n\n\n" + render_output)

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

        render_output = _get_render_output(
            mistakes,
            secret_word,
            guessed_letters,
        )
        clear_before_draw(render_output, 1)

        if _check_win(secret_word, guessed_letters):
            print(
                TEXT_PADDING_LEFT + WIN_MESSAGE,
            )
            user_won = True
            break

    if not user_won:
        print(TEXT_PADDING_LEFT + LOOSE_MESSAGE)

    yesno_prompt = "\n" + TEXT_PADDING_LEFT + PLAY_AGAIN_MESSAGE
    if get_ab_choice(yesno_prompt, "Y", "N"):
        # deliberately not clearing screen to not look frozen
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
        guess = input(TEXT_PADDING_LEFT + GUESS_PROMPT).lower()
        if len(guess) != 1 or not guess.isalpha():
            prompt = TEXT_PADDING_LEFT + INVALID_INPUT_MESSAGE
            draw_wait_clear(prompt, 0.8, 1)
            continue
        return guess


def _get_render_output(
    mistakes: int,
    secret_word: str,
    guessed_letters: list[str],
) -> str:
    """Get output of snowman stage for current number of mistakes."""
    # Build a display version of the secret word.
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    return (
        f"{STAGES[mistakes]}\n"
        + TEXT_PADDING_LEFT
        + WORD_DISPLAY_OUTPUT
        + display_word
        + "\n"
    )


def get_random_word() -> str:
    """Select a random word from the list."""
    return choice(WORDS)
