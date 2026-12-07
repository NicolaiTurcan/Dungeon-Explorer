"""
the Dungeon Explorer game logic
"""

from collections.abc import Callable

from pydantic import BaseModel

# size of the playing field in tiles (the 640x640 px screen holds 10x10 tiles)
MAP_WIDTH, MAP_HEIGHT = 10, 10

# change of (x, y) for each move command
DIRECTIONS = {
    "left": (-1, 0),
    "right": (1, 0),
    "up": (0, -1),
    "down": (0, 1),
}


class Move(BaseModel):
    tile: str
    from_x: int
    from_y: int
    speed_x: int
    speed_y: int
    progress: int = 0
    complete: bool = False
    finished: Callable | None = None


class DungeonGame(BaseModel):
    status: str = "running"
    x: int
    y: int
    moves: list[Move] = []


def move_player(game: DungeonGame, direction: str) -> None:
    """Things that happen when the player walks on stuff"""
    dx, dy = DIRECTIONS[direction]
    new_x, new_y = game.x + dx, game.y + dy
    # stay inside the playing field, otherwise drawing would fail
    if 0 <= new_x < MAP_WIDTH and 0 <= new_y < MAP_HEIGHT:
        game.x, game.y = new_x, new_y


def start_game():
    return DungeonGame(
        x=8,
        y=1,
    )
