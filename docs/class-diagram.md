# Class diagram

Core game classes from [game.py](../game.py). Paste the code block into [mermaid.live](https://mermaid.live) to edit it.

```mermaid
---
title: Dungeon Explorer - core game classes (game.py)
---
classDiagram
    direction TB

    class DungeonGame {
        +GameStatus status
        +int x
        +int y
        +list~list~Tile~~ level
        +int coins
        +int health
        +move_player(direction)
        +arrive()
        +open_secret_doors()
        +press_switches()
        +pick_up_coin()
        +step_on_trap()
        +damage()
    }

    class Move {
        +str tile
        +int from_x
        +int from_y
        +int speed_x
        +int speed_y
        +int progress
        +bool complete
        +finished(game)
    }

    class SecretDoor {
        +tuple trigger
        +tuple door
        +Direction slide
    }

    class Switch {
        +tuple position
        +tuple door
    }

    class Tile {
        <<enumeration>>
        FLOOR = .
        CRACKED_FLOOR = ,
        WALL = #
        FOUNTAIN = F
        STATUE = S
        CLOSED_DOOR = D
        OPEN_DOOR = d
        SWITCH = o
        PRESSED_SWITCH = _
        COIN = €
        TRAP = ^
    }
    note for Tile "BLOCKING: WALL, FOUNTAIN,<br>STATUE, CLOSED_DOOR"

    class GameStatus {
        <<enumeration>>
        running
        game over
        exited
    }

    class Direction {
        <<enumeration>>
        left
        right
        up
        down
    }

    DungeonGame "1" *-- "0..*" SecretDoor : secret_doors
    DungeonGame "1" *-- "0..*" Switch : switches
    DungeonGame "1" *-- "0..*" Move : moves
    DungeonGame "1" --> "*" Tile : level grid
    DungeonGame --> GameStatus : status
    SecretDoor --> Direction : slide
    Move ..> DungeonGame : finished = arrive

    note for DungeonGame "Operations are functions in game.py<br>that take the game as first argument.<br>Health starts at MAX_HEALTH = 3."
    note for Move "A tile sliding to the next tile.<br>The player's move calls arrive(game)<br>when the slide ends."
```
