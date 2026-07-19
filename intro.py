"""Draw a into animation."""

from ascii_art import INTRO
from game_config import TERMINAL_WIDTH_NOTE, TEXT_PADDING_LEFT, WELCOME_MESSAGE
from helpers import clear_lines, draw_wait_clear


def draw_intro() -> None:
    """Draw an ascii art intro sequence."""
    print(INTRO[0])
    _ = input(
        TEXT_PADDING_LEFT * 4
        + WELCOME_MESSAGE
        + "\n"
        + TERMINAL_WIDTH_NOTE
        + "\n",
    )
    clear_lines(INTRO[0].count("\n") + 3)
    for stage in INTRO[1:4]:
        draw_wait_clear(stage, 0.8)

    draw_wait_clear(INTRO[4], 1.8)

    for stage in INTRO[5:9]:
        draw_wait_clear(stage, 0.8)

    draw_wait_clear(INTRO[9], 1.8)
