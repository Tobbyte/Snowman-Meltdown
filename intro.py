"""Draw a into animation."""

from ascii_art import INTRO
from game_config import TEXT_PADDING_LEFT
from helpers import clear_lines, draw_wait_clear


def draw_intro() -> None:
    """Draw an ascii art intro sequence."""
    print(INTRO[0])
    _ = input(
        TEXT_PADDING_LEFT + "WELCOME! Press Enter to beginn the battle! ",
    )
    clear_lines(INTRO[0].count("\n") + 1)
    for stage in INTRO[1:5]:
        draw_wait_clear(stage, 0.8)
    draw_wait_clear(stage, 0.8)
    for stage in INTRO[5:9]:
        draw_wait_clear(stage, 0.9)
    draw_wait_clear(INTRO[9], 1.8)
