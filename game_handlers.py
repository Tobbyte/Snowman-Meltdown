"""Core game logic: guess tracking, art output."""

from random import randint

from game_config import WORDS


def display_game_state(mistakes, secret_word, guessed_letters):
    pass


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[randint(0, len(WORDS) - 1)]
