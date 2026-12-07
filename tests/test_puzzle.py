from game import COIN, MAX_HEALTH, start_game
from tests.helpers import find_path, walk_to

LOCKED_ROOM = (1, 1)


def solve_puzzle(game):
    walk_to(game, game.secret_doors[0].trigger)  # opens the hidden chamber
    walk_to(game, game.switches[0].position)  # opens the locked room


def test_locked_room_cannot_be_reached_at_the_start():
    game = start_game()
    assert find_path(game, LOCKED_ROOM) is None
    assert find_path(game, game.switches[0].position) is None


def test_puzzle_is_solved_by_fountain_then_switch():
    game = start_game()
    solve_puzzle(game)
    walk_to(game, LOCKED_ROOM)


def test_all_coins_can_be_collected_without_stepping_on_a_trap():
    game = start_game()
    coins = [(x, y) for y, row in enumerate(game.level) for x, t in enumerate(row) if t == COIN]
    solve_puzzle(game)
    for x, y in coins:
        if game.level[y][x] == COIN:  # not picked up on the way yet
            walk_to(game, (x, y))
    assert game.coins == len(coins)
    assert game.health == MAX_HEALTH


def test_traps_lie_on_the_shortest_way():
    game = start_game()
    walk_to(game, game.secret_doors[0].trigger)
    target = (5, 6)  # below the trap in the middle passage
    reckless = find_path(game, target, avoid=frozenset())
    careful = find_path(game, target)
    assert reckless is not None and careful is not None
    assert len(reckless) < len(careful)
