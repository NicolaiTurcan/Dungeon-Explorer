from game import MAX_HEALTH, TRAP, DungeonGame, parse_level
from tests.helpers import walk

LEVEL = """
.^.
...
"""


def make_game():
    return DungeonGame(x=0, y=0, level=parse_level(LEVEL))


def test_stepping_on_a_trap_costs_one_health():
    game = make_game()
    walk(game, "right")
    assert (game.x, game.y) == (1, 0)  # traps can be walked on
    assert game.health == MAX_HEALTH - 1


def test_a_trap_stays_and_hurts_every_time():
    game = make_game()
    walk(game, "right")
    walk(game, "right")
    walk(game, "left")
    assert game.level[0][1] == TRAP
    assert game.health == MAX_HEALTH - 2


def test_walking_around_a_trap_is_safe():
    game = make_game()
    walk(game, "down")
    walk(game, "right")
    walk(game, "right")
    walk(game, "up")
    assert (game.x, game.y) == (2, 0)
    assert game.health == MAX_HEALTH
