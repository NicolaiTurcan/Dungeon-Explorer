from main import TILE_IMAGES, TILE_SIZE, read_images


def test_tiles_are_loaded_and_doubled_in_size():
    images = read_images()
    assert images["player"].shape == (TILE_SIZE, TILE_SIZE, 3)


def test_every_map_symbol_has_a_tile_image():
    images = read_images()
    for symbol, name in TILE_IMAGES.items():
        assert name in images, f"no image '{name}.png' for map symbol '{symbol}'"
