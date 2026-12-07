import main
from game import COIN, FLOOR, DungeonGame, parse_level
from main import DUNGEON_SIZE_X, draw
from tests.fakes import fake_images
from tests.helpers import walk

LEVEL = """
.€€
...
"""


def make_game():
    return DungeonGame(x=0, y=0, level=parse_level(LEVEL))


def test_walking_onto_a_coin_collects_it():
    game = make_game()
    walk(game, "right")
    assert game.coins == 1
    assert game.level[0][1] == FLOOR


def test_every_coin_counts_once():
    game = make_game()
    walk(game, "right")
    walk(game, "right")
    walk(game, "left")  # back onto the tile where the first coin was
    assert game.coins == 2
    assert COIN not in game.level[0]


def test_walking_past_coins_does_not_collect_them():
    game = make_game()
    game.y = 1
    walk(game, "right")
    walk(game, "right")
    assert game.coins == 0


def render(game, monkeypatch):
    shown = []
    monkeypatch.setattr(main.cv2, "imshow", lambda title, frame: shown.append(frame))
    draw(game, fake_images(), moves=[])
    return shown[0]


def test_score_area_next_to_the_dungeon_shows_the_count(monkeypatch):
    game = make_game()
    no_coins = render(game, monkeypatch)
    game.coins = 7
    seven_coins = render(game, monkeypatch)

    # the number changes only the score area, the dungeon stays untouched
    assert (no_coins[:, :DUNGEON_SIZE_X] == seven_coins[:, :DUNGEON_SIZE_X]).all()
    assert (no_coins[:, DUNGEON_SIZE_X:] != seven_coins[:, DUNGEON_SIZE_X:]).any()
