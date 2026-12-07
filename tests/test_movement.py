import pytest

from game import (
    CRACKED_FLOOR,
    DIRECTIONS,
    FLOOR,
    FOUNTAIN,
    STATUE,
    WALL,
    DungeonGame,
    move_player,
    parse_level,
)
from main import MOVES

# a small, non-square map: 4 tiles wide, 3 tiles high
SMALL_LEVEL = """
....
....
....
"""


def make_game(x, y):
    return DungeonGame(x=x, y=y, level=parse_level(SMALL_LEVEL))


@pytest.mark.parametrize(
    ("direction", "expected"),
    [("left", (0, 1)), ("right", (2, 1)), ("up", (1, 0)), ("down", (1, 2))],
)
def test_player_moves_in_all_four_directions(direction, expected):
    game = make_game(1, 1)
    move_player(game, direction)
    assert (game.x, game.y) == expected


@pytest.mark.parametrize(
    ("x", "y", "direction"),
    [(0, 1, "left"), (3, 1, "right"), (1, 0, "up"), (1, 2, "down")],
)
def test_player_cannot_leave_the_map(x, y, direction):
    game = make_game(x, y)
    move_player(game, direction)
    assert (game.x, game.y) == (x, y)


@pytest.mark.parametrize("direction", ["left", "right", "up", "down"])
def test_player_is_stopped_by_walls(direction):
    level = """
.#.
#.#
.#.
"""
    game = DungeonGame(x=1, y=1, level=parse_level(level))
    move_player(game, direction)
    assert (game.x, game.y) == (1, 1)


@pytest.mark.parametrize(
    ("symbol", "walkable"),
    [(FLOOR, True), (CRACKED_FLOOR, True), (WALL, False), (FOUNTAIN, False), (STATUE, False)],
)
def test_which_tiles_the_player_can_walk_on(symbol, walkable):
    game = DungeonGame(x=0, y=0, level=[[FLOOR, symbol]])
    move_player(game, "right")
    assert (game.x == 1) is walkable


def test_every_key_triggers_a_known_direction():
    assert set(MOVES.values()) == set(DIRECTIONS)
