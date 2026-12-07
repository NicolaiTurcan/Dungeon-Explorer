import numpy as np
import pytest

from game import MAP_HEIGHT, MAP_WIDTH, DungeonGame, move_player
from main import MOVES, SCREEN_SIZE_X, SCREEN_SIZE_Y, TILE_SIZE, draw_tile


@pytest.mark.parametrize(
    ("direction", "expected"),
    [("left", (4, 5)), ("right", (6, 5)), ("up", (5, 4)), ("down", (5, 6))],
)
def test_player_moves_in_all_four_directions(direction, expected):
    game = DungeonGame(x=5, y=5)
    move_player(game, direction)
    assert (game.x, game.y) == expected


@pytest.mark.parametrize(
    ("x", "y", "direction"),
    [
        (0, 5, "left"),
        (MAP_WIDTH - 1, 5, "right"),
        (5, 0, "up"),
        (5, MAP_HEIGHT - 1, "down"),
    ],
)
def test_player_cannot_leave_the_field(x, y, direction):
    game = DungeonGame(x=x, y=y)
    move_player(game, direction)
    assert (game.x, game.y) == (x, y)


def test_wasd_keys_map_to_all_directions():
    assert MOVES == {"w": "up", "a": "left", "s": "down", "d": "right"}


def test_field_fits_the_screen():
    assert MAP_WIDTH * TILE_SIZE == SCREEN_SIZE_X
    assert MAP_HEIGHT * TILE_SIZE == SCREEN_SIZE_Y


@pytest.mark.parametrize("x", [0, MAP_WIDTH - 1])
@pytest.mark.parametrize("y", [0, MAP_HEIGHT - 1])
def test_player_can_be_drawn_in_every_corner(x, y):
    frame = np.zeros((SCREEN_SIZE_Y, SCREEN_SIZE_X, 3), np.uint8)
    tile = np.full((TILE_SIZE, TILE_SIZE, 3), 255, np.uint8)
    draw_tile(frame, x=x, y=y, image=tile)
    assert frame.sum() == tile.sum()
