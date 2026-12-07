import numpy as np

import main
from game import MAX_HEALTH, DungeonGame, damage, parse_level
from main import DUNGEON_SIZE_X, TILE_SIZE, draw
from tests.fakes import HEART_COLOR, fake_images
from tests.helpers import walk


def make_game():
    return DungeonGame(x=0, y=0, level=parse_level("..."))


def test_the_game_does_not_end_at_the_first_mistake():
    game = make_game()
    assert game.health == MAX_HEALTH > 1
    for _ in range(MAX_HEALTH - 1):
        damage(game)
    assert game.status == "running"
    assert game.health == 1


def test_the_game_is_over_when_health_reaches_zero():
    game = make_game()
    for _ in range(MAX_HEALTH):
        damage(game)
    assert game.health == 0
    assert game.status == "game over"


def test_the_player_cannot_move_after_game_over():
    game = make_game()
    game.health = 1
    damage(game)
    walk(game, "right")
    assert (game.x, game.y) == (0, 0)


def render(game, monkeypatch):
    shown = []
    monkeypatch.setattr(main.cv2, "imshow", lambda title, frame: shown.append(frame))
    draw(game, fake_images(), moves=[])
    return shown[0]


def full_hearts(frame):
    """number of full hearts in the score area"""
    pixels = (frame[:, DUNGEON_SIZE_X:] == HEART_COLOR).all(axis=2).sum()
    return pixels / (TILE_SIZE * TILE_SIZE)


def test_hearts_show_the_remaining_health(monkeypatch):
    game = make_game()
    assert full_hearts(render(game, monkeypatch)) == MAX_HEALTH
    damage(game)
    assert full_hearts(render(game, monkeypatch)) == MAX_HEALTH - 1


def test_game_over_darkens_the_dungeon(monkeypatch):
    game = make_game()
    running = render(game, monkeypatch)
    game.status = "game over"
    over = render(game, monkeypatch)
    tiles = (slice(0, TILE_SIZE), slice(0, 3 * TILE_SIZE))  # the 3 tiles of the map
    assert np.mean(over[tiles]) < np.mean(running[tiles]) / 2
