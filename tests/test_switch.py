from game import (
    CLOSED_DOOR,
    OPEN_DOOR,
    PRESSED_SWITCH,
    SWITCH,
    DungeonGame,
    Switch,
    parse_level,
)
from tests.helpers import walk

# two switches in the top row, each linked to the door below it
LEVEL = """
.o.o
#D#D
....
"""


def make_game():
    return DungeonGame(
        x=0,
        y=0,
        level=parse_level(LEVEL),
        switches=[Switch(position=(1, 0), door=(1, 1)), Switch(position=(3, 0), door=(3, 1))],
    )


def test_closed_door_blocks_until_its_switch_is_pressed():
    game = make_game()
    game.x, game.y = 1, 2
    walk(game, "up")
    assert (game.x, game.y) == (1, 2)  # the closed door blocks

    game.x, game.y = 0, 0
    walk(game, "right")  # onto the first switch
    walk(game, "down")  # into the opened doorway
    walk(game, "down")
    assert (game.x, game.y) == (1, 2)


def test_switch_opens_only_its_own_door_and_looks_pressed():
    game = make_game()
    walk(game, "right")
    assert game.level[0][1] == PRESSED_SWITCH
    assert game.level[1][1] == OPEN_DOOR
    assert game.level[0][3] == SWITCH
    assert game.level[1][3] == CLOSED_DOOR


def test_walking_past_a_switch_does_not_press_it():
    game = make_game()
    game.y = 2
    walk(game, "right")  # below the door, not on the switch
    assert game.level[1][1] == CLOSED_DOOR
