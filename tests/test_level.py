import numpy as np

import main
from game import FLOOR, parse_level, start_game
from main import SCREEN_SIZE_X, SCREEN_SIZE_Y, TILE_SIZE, draw

FLOOR_COLOR = 100
PLAYER_COLOR = 255


def fake_images():
    """single-colored tiles, so the screen content is easy to check"""
    return {
        "floor": np.full((TILE_SIZE, TILE_SIZE, 3), FLOOR_COLOR, np.uint8),
        "player": np.full((TILE_SIZE, TILE_SIZE, 3), PLAYER_COLOR, np.uint8),
    }


def test_parse_level_creates_one_row_per_line_and_one_tile_per_character():
    level = parse_level("\n.....\n.....\n.....\n")
    assert len(level) == 3
    assert all(row == list(".....") for row in level)


def test_start_level_is_floor_only_and_fills_the_screen():
    game = start_game()
    assert all(tile == FLOOR for row in game.level for tile in row)
    assert len(game.level) * TILE_SIZE == SCREEN_SIZE_Y
    assert all(len(row) * TILE_SIZE == SCREEN_SIZE_X for row in game.level)
    assert game.level[game.y][game.x] == FLOOR


def test_floor_is_drawn_everywhere_and_player_on_top(monkeypatch):
    shown = []
    monkeypatch.setattr(main.cv2, "imshow", lambda title, frame: shown.append(frame))
    game = start_game()

    draw(game, fake_images(), moves=[])

    frame = shown[0]
    for y in range(len(game.level)):
        for x in range(len(game.level[y])):
            tile = frame[y * TILE_SIZE : (y + 1) * TILE_SIZE, x * TILE_SIZE : (x + 1) * TILE_SIZE]
            expected = PLAYER_COLOR if (x, y) == (game.x, game.y) else FLOOR_COLOR
            assert (tile == expected).all(), f"wrong tile at ({x}, {y})"
