"""helpers that play the game logic without a window"""

from collections import deque

from game import BLOCKING, DIRECTIONS, TRAP, DungeonGame, move_player


def finish_slides(game: DungeonGame) -> None:
    """runs the callbacks of all moves, as the game loop does when a slide ends"""
    moves, game.moves = game.moves, []
    for move in moves:
        if move.finished is not None:
            move.finished(game)


def walk(game: DungeonGame, direction: str) -> None:
    """one step, including everything that happens on arrival"""
    move_player(game, direction)
    finish_slides(game)


def find_path(
    game: DungeonGame, target: tuple[int, int], avoid: frozenset[str] = frozenset({TRAP})
) -> list[str] | None:
    """
    shortest list of directions to the target on the current map, or None;
    like a careful player, it does not step on tiles in avoid (traps by default)
    """
    start = (game.x, game.y)
    came_from: dict[tuple[int, int], tuple[tuple[int, int], str] | None] = {start: None}
    todo = deque([start])
    while todo:
        x, y = todo.popleft()
        if (x, y) == target:
            path = []
            step = came_from[target]
            while step is not None:
                previous, direction = step
                path.append(direction)
                step = came_from[previous]
            return path[::-1]
        for direction, (dx, dy) in DIRECTIONS.items():
            nx, ny = x + dx, y + dy
            if not (0 <= ny < len(game.level) and 0 <= nx < len(game.level[ny])):
                continue
            if game.level[ny][nx] in BLOCKING | avoid or (nx, ny) in came_from:
                continue
            came_from[(nx, ny)] = ((x, y), direction)
            todo.append((nx, ny))
    return None


def walk_to(
    game: DungeonGame, target: tuple[int, int], avoid: frozenset[str] = frozenset({TRAP})
) -> None:
    path = find_path(game, target, avoid)
    assert path is not None, f"no way from {(game.x, game.y)} to {target}"
    for direction in path:
        walk(game, direction)
    assert (game.x, game.y) == target
