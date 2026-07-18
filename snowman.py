"""A hangman-style word guessing game.

Main entry point and orchestrator.
"""

from game_handlers import display_game_state, get_random_word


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


if __name__ == "__main__":
    play_game()
