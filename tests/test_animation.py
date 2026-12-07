import numpy as np
import pytest

import main
from game import DIRECTIONS, PLAYER_SPEED, WALL, DungeonGame, move_player, parse_level
from main import TILE_SIZE, clean_moves, draw
from tests.fakes import PLAYER_COLOR, fake_images

LEVEL = """
...
...
...
"""


def player_position(frame):
    """top-left pixel of the player on the screen"""
    ys, xs = np.nonzero((frame == PLAYER_COLOR).all(axis=2))
    return int(xs.min()), int(ys.min())


def test_player_never_overshoots_the_target_tile():
    assert TILE_SIZE % PLAYER_SPEED == 0


def test_blocked_step_does_not_start_a_slide():
    game = DungeonGame(x=0, y=0, level=[[".", WALL]])
    move_player(game, "right")
    assert game.moves == []


@pytest.mark.parametrize("direction", ["left", "right", "up", "down"])
def test_player_slides_pixel_by_pixel_to_the_next_tile(direction, monkeypatch):
    shown = []
    monkeypatch.setattr(main.cv2, "imshow", lambda title, frame: shown.append(frame))
    images = fake_images()
    game = DungeonGame(x=1, y=1, level=parse_level(LEVEL))
    dx, dy = DIRECTIONS[direction]
    start = (TILE_SIZE, TILE_SIZE)
    target = (TILE_SIZE + dx * TILE_SIZE, TILE_SIZE + dy * TILE_SIZE)

    move_player(game, direction)
    moves = []
    frames = TILE_SIZE // PLAYER_SPEED
    for _ in range(frames + 1):  # the whole slide plus one frame standing still
        draw(game, images, moves)
        moves = clean_moves(game, moves)

    positions = [player_position(frame) for frame in shown]
    expected = [
        (start[0] + i * dx * PLAYER_SPEED, start[1] + i * dy * PLAYER_SPEED) for i in range(frames)
    ]
    assert positions[:frames] == expected
    assert positions[frames] == target
    assert moves == []  # the slide is finished, so the player accepts new keys again
