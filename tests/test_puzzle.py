from game import start_game
from tests.helpers import find_path, walk_to

LOCKED_ROOM = (1, 1)


def test_locked_room_cannot_be_reached_at_the_start():
    game = start_game()
    assert find_path(game, LOCKED_ROOM) is None
    assert find_path(game, game.switches[0].position) is None


def test_puzzle_is_solved_by_fountain_then_switch():
    game = start_game()
    walk_to(game, game.secret_doors[0].trigger)  # opens the hidden chamber
    walk_to(game, game.switches[0].position)  # opens the locked room
    walk_to(game, LOCKED_ROOM)
