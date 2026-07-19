"""A hangman-style word guessing game.

Main entry point.
"""

from game_logic import play_game
from intro import draw_intro

if __name__ == "__main__":
    draw_intro()
    play_game()
