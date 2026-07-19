"""Helper methods."""

from time import sleep

from game_config import TEXT_PADDING_LEFT


def clear_before_draw(output: str, additional_lines: int = 0) -> None:
    """Clear terminal and draw output.

    Removes count of lines printed, optionally takes
    num of additional lines to clear.
    """
    clear_lines(output.count("\n") + 1 + additional_lines)
    print(output)


def clear_lines(num_lines: int) -> None:
    """Delete last num_lines lines from output."""
    for _ in range(num_lines):
        print("\033[F\033[K", end="")


def clear_screen() -> None:
    """Clear terminal, move cursor top left."""
    print("\033[2J\033[H", end="")


def get_ab_choice(prompt: str, opt_a: str, opt_b: str) -> bool:
    """Ask user to choose between opt_a and opt_b.

    Returns True for opt_a,
    returns False for opt_b.
    """
    while True:
        user_choice = input(prompt).strip()
        if user_choice not in (opt_a, opt_b):
            print(TEXT_PADDING_LEFT + f'Choose "{opt_a}" or "{opt_b}": ')
        else:
            break

    return user_choice == opt_a


def draw_wait_clear(
    output: str,
    wait: float,
    additional_lines: int = 0,
) -> None:
    """Print and wait and clear output."""
    print(output)
    sleep(wait)
    clear_lines(output.count("\n") + 1 + additional_lines)
