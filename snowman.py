"""A hangman-style word guessing game.

Main entry point and orchestrator.
"""

from game_handlers import get_random_word


def play_game():
    secret_word = get_random_word()
    print("Welcome to Snowman Meltdown!")
    print(
        "Secret word selected: " + secret_word,
    )  # for testing, later remove this line

    # TODO: Build your game loop here.
    # For now, simply prompt the user once:
    guess = input("Guess a letter: ").lower()
    print("You guessed:", guess)


if __name__ == "__main__":
    play_game()
