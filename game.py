"""
the Dungeon Explorer game logic
"""

from collections.abc import Callable

from pydantic import BaseModel

# map symbols, one character per tile
FLOOR = "."
CRACKED_FLOOR = ","
WALL = "#"
FOUNTAIN = "F"
STATUE = "S"
CLOSED_DOOR = "D"
OPEN_DOOR = "d"
SWITCH = "o"
PRESSED_SWITCH = "_"
COIN = "€"
TRAP = "^"

# tiles the player cannot walk through; every other tile can be walked on
BLOCKING = {WALL, FOUNTAIN, STATUE, CLOSED_DOOR}

# the first level: a 10 x 10 room surrounded by walls.
# Puzzle: standing next to the fountain opens a hidden chamber (lower right),
# the switch inside it opens the door to the locked room (upper left).
START_LEVEL = """
##########
#..D.....#
#€^##..S.#
#.€#..F..#
#..#€.##€#
####.^#..#
####..####
#S^...#,€#
#.,€.##.o#
##########
"""

# how fast the player slides to the next tile, in pixels per frame;
# must divide the tile size (64 px), so the slide ends exactly on the tile
PLAYER_SPEED = 8

# a secret door slides away slower, so the player notices it (pixels per frame)
SECRET_DOOR_SPEED = 2

# health at the start; every damage takes one point
MAX_HEALTH = 3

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


class SecretDoor(BaseModel):
    """a wall tile that opens when the player reaches the trigger tile"""

    trigger: tuple[int, int]
    door: tuple[int, int]
    slide: str  # direction in which the wall slides away


class Switch(BaseModel):
    """a switch on the floor that opens a door when the player steps on it"""

    position: tuple[int, int]
    door: tuple[int, int]


class DungeonGame(BaseModel):
    status: str = "running"
    x: int
    y: int
    level: list[list[str]]
    secret_doors: list[SecretDoor] = []
    switches: list[Switch] = []
    coins: int = 0
    health: int = MAX_HEALTH
    moves: list[Move] = []


def parse_level(text: str) -> list[list[str]]:
    """Turns a text map into a grid of rows, one character per tile"""
    return [list(row) for row in text.strip().splitlines()]


def open_secret_doors(game: DungeonGame) -> None:
    """Opens every secret door whose trigger tile the player stands on"""
    for secret in list(game.secret_doors):
        if (game.x, game.y) != secret.trigger:
            continue
        x, y = secret.door
        game.level[y][x] = FLOOR
        # the wall image slides off the opened tile
        dx, dy = DIRECTIONS[secret.slide]
        game.moves.append(
            Move(
                tile="wall",
                from_x=x,
                from_y=y,
                speed_x=dx * SECRET_DOOR_SPEED,
                speed_y=dy * SECRET_DOOR_SPEED,
            )
        )
        game.secret_doors.remove(secret)  # a door opens only once


def press_switches(game: DungeonGame) -> None:
    """Opens the door of every switch the player stands on"""
    for switch in list(game.switches):
        if (game.x, game.y) != switch.position:
            continue
        game.level[game.y][game.x] = PRESSED_SWITCH
        door_x, door_y = switch.door
        game.level[door_y][door_x] = OPEN_DOOR
        game.switches.remove(switch)  # a switch works only once


def pick_up_coin(game: DungeonGame) -> None:
    """Collects the coin the player stands on"""
    if game.level[game.y][game.x] == COIN:
        game.level[game.y][game.x] = FLOOR
        game.coins += 1


def step_on_trap(game: DungeonGame) -> None:
    """A trap hurts the player every time they step on it"""
    if game.level[game.y][game.x] == TRAP:
        damage(game)


def arrive(game: DungeonGame) -> None:
    """Things that happen when the player has reached a new tile"""
    open_secret_doors(game)
    press_switches(game)
    pick_up_coin(game)
    step_on_trap(game)


def damage(game: DungeonGame) -> None:
    """The player gets hurt and loses one health point; at zero the game is over"""
    game.health -= 1
    if game.health <= 0:
        game.status = "game over"


def move_player(game: DungeonGame, direction: str) -> None:
    """Things that happen when the player walks on stuff"""
    if game.status != "running":
        return
    dx, dy = DIRECTIONS[direction]
    new_x, new_y = game.x + dx, game.y + dy
    # stay inside the map, otherwise drawing would fail
    if not (0 <= new_y < len(game.level) and 0 <= new_x < len(game.level[new_y])):
        return
    if game.level[new_y][new_x] in BLOCKING:
        return
    # let the player slide from the old tile to the new one
    game.moves.append(
        Move(
            tile="player",
            from_x=game.x,
            from_y=game.y,
            speed_x=dx * PLAYER_SPEED,
            speed_y=dy * PLAYER_SPEED,
            finished=arrive,
        )
    )
    game.x, game.y = new_x, new_y


def start_game():
    return DungeonGame(
        x=8,
        y=1,
        level=parse_level(START_LEVEL),
        # standing next to the fountain opens the hidden chamber
        secret_doors=[SecretDoor(trigger=(5, 3), door=(8, 6), slide="right")],
        switches=[Switch(position=(8, 8), door=(3, 1))],
    )
