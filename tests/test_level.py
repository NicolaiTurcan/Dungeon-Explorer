import numpy as np

import main
from game import FLOOR, WALL, parse_level, start_game
from main import SCREEN_SIZE_X, SCREEN_SIZE_Y, TILE_SIZE, draw, draw_tile

FLOOR_COLOR = 100
WALL_COLOR = 50
PLAYER_COLOR = 255


def solid_tile(color, alpha=255):
    """a single-colored BGRA tile, so the screen content is easy to check"""
    tile = np.full((TILE_SIZE, TILE_SIZE, 4), color, np.uint8)
    tile[:, :, 3] = alpha
    return tile


def fake_images():
    return {
        "floor": solid_tile(FLOOR_COLOR),
        "wall": solid_tile(WALL_COLOR),
        "player": solid_tile(PLAYER_COLOR),
    }


def test_parse_level_creates_one_row_per_line_and_one_tile_per_character():
    level = parse_level("\n.....\n.....\n.....\n")
    assert len(level) == 3
    assert all(row == list(".....") for row in level)


def test_start_level_is_walled_in_and_fills_the_screen():
    game = start_game()
    level = game.level
    assert all(tile == WALL for tile in level[0] + level[-1])
    assert all(row[0] == WALL and row[-1] == WALL for row in level)
    assert len(level) * TILE_SIZE == SCREEN_SIZE_Y
    assert all(len(row) * TILE_SIZE == SCREEN_SIZE_X for row in game.level)
    assert game.level[game.y][game.x] == FLOOR


def test_every_tile_is_drawn_with_its_own_image_and_player_on_top(monkeypatch):
    shown = []
    monkeypatch.setattr(main.cv2, "imshow", lambda title, frame: shown.append(frame))
    game = start_game()

    draw(game, fake_images(), moves=[])

    frame = shown[0]
    for y in range(len(game.level)):
        for x in range(len(game.level[y])):
            tile = frame[y * TILE_SIZE : (y + 1) * TILE_SIZE, x * TILE_SIZE : (x + 1) * TILE_SIZE]
            if (x, y) == (game.x, game.y):
                expected = PLAYER_COLOR
            else:
                expected = {FLOOR: FLOOR_COLOR, WALL: WALL_COLOR}[game.level[y][x]]
            assert (tile == expected).all(), f"wrong tile at ({x}, {y})"


def test_transparent_pixels_keep_the_background():
    frame = np.full((TILE_SIZE, TILE_SIZE, 3), FLOOR_COLOR, np.uint8)
    tile = solid_tile(PLAYER_COLOR)
    tile[: TILE_SIZE // 2, :, 3] = 0  # upper half fully transparent

    draw_tile(frame, x=0, y=0, image=tile)

    assert (frame[: TILE_SIZE // 2] == FLOOR_COLOR).all()
    assert (frame[TILE_SIZE // 2 :] == PLAYER_COLOR).all()
