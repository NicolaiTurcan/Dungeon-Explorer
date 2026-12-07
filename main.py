"""
graphics engine for 2D games
"""

import os

import cv2
import numpy as np

from game import (
    CLOSED_DOOR,
    COIN,
    CRACKED_FLOOR,
    FLOOR,
    FOUNTAIN,
    MAX_HEALTH,
    OPEN_DOOR,
    PRESSED_SWITCH,
    STATUE,
    SWITCH,
    TRAP,
    WALL,
    move_player,
    start_game,
)

TILE_PATH = os.path.split(__file__)[0] + "/tiles"

# title of the game window
GAME_TITLE = "Dungeon Explorer"

# map keyboard keys to move commands
MOVES = {
    "a": "left",
    "d": "right",
    "w": "up",
    "s": "down",
}

# map symbols to tile image names
TILE_IMAGES = {
    FLOOR: "floor",
    CRACKED_FLOOR: "cracked_floor",
    WALL: "wall",
    FOUNTAIN: "fountain",
    STATUE: "statue",
    CLOSED_DOOR: "closed_door",
    OPEN_DOOR: "open_door",
    SWITCH: "switch",
    PRESSED_SWITCH: "switch_pressed",
    COIN: "coin",
    TRAP: "trap",
}

#
# constants measured in pixels
#
TILE_SIZE = 64
DUNGEON_SIZE_X = 640  # the dungeon on the left
SCORE_SIZE_X = 192  # the score area on the right
SCREEN_SIZE_X, SCREEN_SIZE_Y = DUNGEON_SIZE_X + SCORE_SIZE_X, 640

# color of the score numbers (BGR)
SCORE_COLOR = (0, 215, 255)


def read_image(filename: str) -> np.ndarray:
    """
    Reads an image with its transparency (BGRA) from the given filename
    and doubles its size.
    If the image file does not exist, an error is created.
    """
    img = cv2.imread(filename, cv2.IMREAD_UNCHANGED)  # sometimes returns None
    if img is None:
        raise OSError(f"Image not found: '{filename}'")
    if img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)  # add a fully opaque alpha channel
    img = np.kron(img, np.ones((2, 2, 1), dtype=img.dtype))  # double image size
    return img


def read_images():
    return {
        filename[:-4]: read_image(os.path.join(TILE_PATH, filename))
        for filename in os.listdir(TILE_PATH)
        if filename.endswith(".png")
    }


def draw_tile(frame, x, y, image, xbase=0, ybase=0):
    # calculate screen position in pixels
    xpos = xbase + x * TILE_SIZE
    ypos = ybase + y * TILE_SIZE
    # blend the image onto the screen, transparent pixels keep what is below
    region = frame[ypos : ypos + TILE_SIZE, xpos : xpos + TILE_SIZE]
    alpha = image[:, :, 3:] / 255
    region[:] = image[:, :, :3] * alpha + region * (1 - alpha)


def draw_move(frame, move, images):
    draw_tile(
        frame,
        x=move.from_x,
        y=move.from_y,
        image=images[move.tile],
        xbase=move.progress * move.speed_x,
        ybase=move.progress * move.speed_y,
    )
    move.progress += 1


def clean_moves(game, moves):
    result = []
    for m in moves:
        if m.progress * max(abs(m.speed_x), abs(m.speed_y)) < TILE_SIZE:
            result.append(m)
        else:
            m.complete = True
            if m.finished is not None:
                m.finished(game)
    return result


def draw_level(frame, level, images):
    """draws one tile image for every symbol of the map"""
    floor = images[TILE_IMAGES[FLOOR]]
    for y, row in enumerate(level):
        for x, symbol in enumerate(row):
            # floor underneath, so transparent tiles like the fountain stand on the ground
            draw_tile(frame=frame, x=x, y=y, image=floor)
            if symbol != FLOOR:
                draw_tile(frame=frame, x=x, y=y, image=images[TILE_IMAGES[symbol]])


def draw_score(frame, game, images):
    """draws the coin counter in the score area next to the dungeon"""
    draw_tile(frame=frame, x=0, y=0, image=images["coin"], xbase=DUNGEON_SIZE_X + 16, ybase=16)
    cv2.putText(
        frame,
        str(game.coins),
        org=(DUNGEON_SIZE_X + 96, 64),
        fontFace=cv2.FONT_HERSHEY_SIMPLEX,
        fontScale=1.2,
        color=SCORE_COLOR,
        thickness=2,
        lineType=cv2.LINE_AA,
    )


def draw_health(frame, game, images):
    """draws a row of hearts below the coins; lost hearts are dimmed"""
    heart = images["heart"]
    lost_heart = heart.copy()
    lost_heart[:, :, :3] //= 4
    for i in range(MAX_HEALTH):
        image = heart if i < game.health else lost_heart
        draw_tile(frame=frame, x=i, y=1, image=image, xbase=DUNGEON_SIZE_X, ybase=32)


def draw_game_over(frame):
    """darkens the dungeon and writes GAME OVER on top of it"""
    dungeon = frame[:, :DUNGEON_SIZE_X]
    dungeon[:] = dungeon // 3
    cv2.putText(
        dungeon,
        "GAME OVER",
        org=(110, 330),
        fontFace=cv2.FONT_HERSHEY_SIMPLEX,
        fontScale=2.2,
        color=(60, 60, 230),
        thickness=5,
        lineType=cv2.LINE_AA,
    )


def is_player_moving(moves):
    return any([m for m in moves if m.tile == "player"])


def draw(game, images, moves):
    # initialize screen
    frame = np.zeros((SCREEN_SIZE_Y, SCREEN_SIZE_X, 3), np.uint8)

    # draw the dungeon first, so everything else appears on top of it
    draw_level(frame=frame, level=game.level, images=images)
    draw_score(frame=frame, game=game, images=images)
    draw_health(frame=frame, game=game, images=images)

    # draw player
    while game.moves:
        moves.append(game.moves.pop())
    if not is_player_moving(moves):
        draw_tile(frame=frame, x=game.x, y=game.y, image=images["player"])

    # draw everything that moves
    for m in moves:
        draw_move(frame=frame, move=m, images=images)

    if game.status == "game over":
        draw_game_over(frame)

    # display complete image
    cv2.imshow(GAME_TITLE, frame)


def handle_keyboard(game):
    """keys are mapped to move commands"""
    key = chr(cv2.waitKey(1) & 0xFF)
    if key == "q":
        game.status = "exited"
    return MOVES.get(key)


def main():
    images = read_images()
    game = start_game()
    queued_move = None
    moves = []
    # after game over the window stays open until the player presses Q
    while game.status != "exited":
        draw(game, images, moves)
        moves = clean_moves(game, moves)
        queued_move = handle_keyboard(game)
        if not is_player_moving(moves) and queued_move:
            move_player(game, queued_move)

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
