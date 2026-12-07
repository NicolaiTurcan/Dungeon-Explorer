from game import move_player, start_game
from main import MOVES, TILE_SIZE, read_images


def test_tiles_are_loaded_and_doubled_in_size():
    images = read_images()
    assert "player" in images
    assert images["player"].shape == (TILE_SIZE, TILE_SIZE, 3)


def test_keys_a_and_d_map_to_left_and_right():
    assert MOVES["a"] == "left"
    assert MOVES["d"] == "right"


def test_player_moves_left_and_right():
    game = start_game()
    x = game.x
    move_player(game, "right")
    assert game.x == x + 1
    move_player(game, "left")
    move_player(game, "left")
    assert game.x == x - 1
