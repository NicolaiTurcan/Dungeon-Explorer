"""single-colored fake tile images, so the screen content is easy to check"""

import numpy as np

from main import TILE_IMAGES, TILE_SIZE

FLOOR_COLOR = 100
PLAYER_COLOR = 255
HEART_COLOR = 240

# a distinct gray value for every map tile image
TILE_COLORS = {name: 10 + 20 * i for i, name in enumerate(TILE_IMAGES.values())}


def solid_tile(color, alpha=255):
    """a single-colored BGRA tile"""
    tile = np.full((TILE_SIZE, TILE_SIZE, 4), color, np.uint8)
    tile[:, :, 3] = alpha
    return tile


def fake_images():
    images = {name: solid_tile(color) for name, color in TILE_COLORS.items()}
    images["player"] = solid_tile(PLAYER_COLOR)
    images["heart"] = solid_tile(HEART_COLOR)
    return images
