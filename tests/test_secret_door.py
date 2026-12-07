import numpy as np

import main
from game import (
    FLOOR,
    SECRET_DOOR_SPEED,
    WALL,
    DungeonGame,
    SecretDoor,
    move_player,
    parse_level,
)
from main import TILE_SIZE, clean_moves, draw
from tests.fakes import TILE_COLORS, fake_images
from tests.helpers import finish_slides, walk

# the player starts left of the trigger; the door is right of it and slides down
LEVEL = """
...
..#
...
"""


def make_game():
    return DungeonGame(
        x=0,
        y=1,
        level=parse_level(LEVEL),
        secret_doors=[SecretDoor(trigger=(1, 1), door=(2, 1), slide="down")],
    )


def test_door_opens_only_after_the_player_has_reached_the_trigger():
    game = make_game()
    move_player(game, "right")
    assert game.level[1][2] == WALL  # still sliding towards the trigger
    finish_slides(game)
    assert game.level[1][2] == FLOOR


def test_other_tiles_do_not_open_the_door():
    game = make_game()
    walk(game, "up")
    walk(game, "right")  # passes above the trigger
    assert game.level[1][2] == WALL


def test_door_opens_only_once():
    game = make_game()
    walk(game, "right")
    walk(game, "left")
    move_player(game, "right")
    finish_slides(game)
    assert game.moves == []  # no second wall animation


def test_wall_slides_away_and_leaves_floor_behind(monkeypatch):
    shown = []
    monkeypatch.setattr(main.cv2, "imshow", lambda title, frame: shown.append(frame))
    game = make_game()
    move_player(game, "right")

    moves = []
    while True:
        draw(game, fake_images(), moves)
        moves = clean_moves(game, moves)
        if not moves and not game.moves:
            break
    draw(game, fake_images(), moves)

    # top edge of the wall image in the door column, frame by frame
    door_column = slice(2 * TILE_SIZE, 3 * TILE_SIZE)
    wall_tops = []
    for frame in shown:
        rows = np.nonzero((frame[:, door_column] == TILE_COLORS["wall"]).all(axis=(1, 2)))[0]
        if len(rows):
            wall_tops.append(int(rows.min()))
    slide_frames = TILE_SIZE // SECRET_DOOR_SPEED
    assert wall_tops[-slide_frames:] == [
        TILE_SIZE + i * SECRET_DOOR_SPEED for i in range(slide_frames)
    ]
    last = shown[-1]
    assert (last[TILE_SIZE : 2 * TILE_SIZE, door_column] == TILE_COLORS["floor"]).all()
