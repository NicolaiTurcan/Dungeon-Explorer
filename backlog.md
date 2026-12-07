# Dungeon Explorer – Product Backlog

## Goal

Create a 2D game in Python.
In the game, the player moves through a map built from 32 x 32 pixel tiles. Select some of the user stories from the list below.

You can give the game your own taste. Here are some ideas:

- a slow-paced puzzle game
- a fast action-game
- dialog with in-game NPCs (through an LLM)
- customize graphics and/or sound


---

### US-01 Development environment

As a developer, I want a project environment up, so that I can run my program and run automated checks.

**Acceptance criteria**
- uv is configured with Python 3.13
- files for claude created with /init
- quality checks (ruff, ty, pytest, CI and/or prek) are in place
- A `hello.py` program runs

### US-02 Run the prototype

As a developer, I want to run a minimal graphical program, so that I have a working starting point for the game.

**Acceptance criteria**
- The prototype files and tile images are in the project folder, with the `tiles/` folder next to the Python files.
- Dependencies (`opencv-binary`) are installed.
- Running `main.py` opens a window in which a character moves left and right with the keys A and D.

**Data files**
- main.py
- game.py
- tile_images.zip

### US-04 Move in all four directions
As a player, I want to move the character up and down as well as left and right, so that I can explore the whole screen.

**Acceptance criteria**
- all 4 directions work.
- The program does not crash during normal play.

### US-05 Version control
As a developer, I want my project in a git repository on GitHub, so that my work is backed up and can be shared.

**Acceptance criteria**
- A repository with a README, a Python `.gitignore` and a license exists on GitHub.
- The prototype code is committed and pushed


### US-06 See a dungeon floor
As a player, I want the character to walk on a stone floor, so that the game looks like a dungeon.

**Acceptance criteria**
- The game stores the dungeon as a grid of rows, where each character stands for one tile (e.g. a 10 x 10 map).
- A map consisting only of floor tiles is defined when the game starts.
- Every tile of the map is drawn on screen using the floor image.
- The character still moves over the floor.


### US-07 Be stopped by walls
As a player, I want walls that I cannot walk through, so that I cannot leave the dungeon and the level has a layout.

**Acceptance criteria**
- Walls are written into the map with the symbol `#`, e.g. as a border around the dungeon. The map size does not change.
- Wall tiles are drawn with the wall image, floor tiles keep their own image.
- The character does not move when the next tile in the chosen direction is a wall.


### US-08 Decorate the dungeon
As a player, I want decorative elements such as a fountain, so that the dungeon looks more interesting.

**Acceptance criteria**
- At least one additional tile type has its own symbol in the map.
- It is clearly defined whether the character can walk over it.

### US-09 Finish the game on the stairs
As a player, I want to leave the dungeon by walking onto stairs, so that the game has a goal and an ending.

**Acceptance criteria**
- Stairs are placed in the map with the symbol `x`.
- Stairs are drawn with the stairs image.
- The game window closes when you step on the stairs.


### US-10 Smooth movement
As a player, I want the character to slide from tile to tile instead of jumping, so that the game feels fluid.

**Acceptance criteria**
- The character visibly slides in all four directions at a speed that looks good.

**Data files**
- main.py already contains the code that animates and finishes moves

### US-11 Hidden door that opens at a location
As a player, I want a secret door that opens when I reach a certain spot, so that I can discover hidden areas.

**Acceptance criteria**
- Reaching a defined trigger location replaces one wall tile by a floor tile.
- The wall slides away with an animation instead of vanishing instantly.


### US-12 Switch that opens a door
As a player, I want to step on a switch that opens a hidden door, so that I can solve small puzzles.

**Acceptance criteria**
- A switch and a closed door have their own symbols in the map; the closed door blocks the player.
- Stepping on a switch opens the door linked to it: the door becomes an open door the player can walk through.
- The switch is shown as pressed afterwards; other doors stay closed.
- The start level contains a small puzzle: the switch is in the hidden chamber and opens a locked room.


### US-13 Collect coins
As a player, I want to pick up coins and see my total, so that I have a score to improve.

**Acceptance criteria**
- Coins are placed in the map with a symbol (e.g. `€`) and drawn with the coin image.
- Walking onto a coin removes it from the map and increases a coin counter by one.
- The counter is displayed as a number in a score area next to the dungeon.

### US-14 Health and damage
As a player, I want a health value that goes down when I get hurt, so that the game has risk but does not end at the first mistake.

**Acceptance criteria**
- The game stores an initial health value.
- A damage function reduces health by one; at zero or less the game is over
- Health is displayed as a bar or as a row of heart icons next to the dungeon.

### US-15 Traps
As a player, I want traps that hurt me, so that I must choose my path carefully.

**Acceptance criteria**
- Traps are placed in the map with the symbol `^` and drawn with the trap image.
- Traps can be walked on, but stepping on one costs one health point, every time.
- In the start level every trap can be avoided: the puzzle and all coins can be reached without damage, but traps lie on some of the shortest ways.

### US-16 Pick up keys into an inventory
As a player, I want to pick up keys

**Acceptance criteria**
- Keys have a map symbol and are drawn with the key image.
- Walking onto a key removes it from the map and appends `"key"` to an ordered inventory list.
- Several keys can be held at once.

### US-17 Unlock doors
As a player, I want to open closed doors with a key, so that keys have a purpose.

**Acceptance criteria**
- Closed (`D`) and open (`d`) doors are placed in the map and drawn with their own images.
- Walking into a closed door while holding a key opens it and uses up exactly one key.
- Without a key, the closed door stays closed and blocks the player.

### US-18 Keys in different colors
As a player, I want keys and doors in different colors, so that each key opens only its matching door.

**Acceptance criteria**
- Each color has its own map symbol and tile name (e.g. `b:blue_key`, `r:red_key`).
- A key only opens a door of the same color.
- All colored keys appear correctly in the inventory.

### US-19 Healing potion
As a player, I want to find potions that restore health, so that I can recover from wounds.

**Acceptance criteria**
- Picking up a potion increases health.

### US-20 Teleporters
As a player, I want to step on a teleporter and appear somewhere else, so that levels can contain shortcuts and puzzles.

**Acceptance criteria**
- Stepping on a teleporter moves the player to its target position.

### US-21 Fireballs that fly back and forth
As a player, I want fireballs that patrol the dungeon, so that I must avoid moving dangers.

**Acceptance criteria**
- several fireballs can exist in one level.
- Fireballs fly over free tiles (including coins and keys) and reverse direction when they hit an obstacle.
- The player loses health when a fireball moves into the player


### US-22 Randomly moving skeletons
As a player, I want skeletons that wander around randomly

**Acceptance criteria**
- Each step a skeleton picks a random direction and only moves if the target tile is free.
- Skeletons hurt the player on contact, whoever moves into whom.
- Several skeletons can exist in one level.

### US-23 More monsters

Add additional monster types.

### US-24 Pushable boxes
As a player, I want to push boxes across the floor, so that I can solve Sokoban-style puzzles.

**Acceptance criteria**
- No box in front of the player: normal movement.
- A box with a free tile behind it: box and player both move one tile.
- A box with a wall or another box behind it: neither moves.
- One original Sokoban level is playable as a puzzle level.

- sokoban.gif


### US-25 Multiple levels
As a player, I want to travel through several levels, so that the game lasts longer and offers more puzzles.

**Acceptance criteria**
- Stepping on stairs loads the next level; leaving the last level finishes the game.
- A level keeps its state when the player leaves and returns (e.g. stairs leading back).


### US-26 Title screen
As a player, I want a title screen before the game starts, so that the game feels complete.

**Acceptance criteria**
- A full-size image is shown, with a line of text in a black strip below it.
- The game starts when any key is pressed.
- (Optional) Different end screens are shown for winning and losing.


### US-27 Background music
As a player, I want background music, so that the game has atmosphere.

**Acceptance criteria**
- A freely licensed or AI-generated MP3 file is added to the project.
- The music starts with the game and loops continuously.
- The music stops when the program ends.
- use pygame to play music

**Data files**
- look for music files on opengameart.org

### US-28 Explosions
As a player, I want animated explosions when something blows up, so that events feel impactful.

**Acceptance criteria**
- An explosion has a position, a current frame, a delay between frames and a completion flag.
- The explosion image sheet (16 frames, 4 per row) is loaded and the correct frame is drawn at the explosion's position.
- Explosions can be created from any game event.
- Completed explosions are removed from the game.

**Data files**
- https://opengameart.org/content/32x32-explosion

### US-29 Special effects
As a player, I want visual effects such as noise, fading and blinking text, so that important moments stand out.

**Acceptance criteria**
- A generic effect class exists with a position, a countdown and an overridable draw method.
- At least two subclasses implement different effects (e.g. random noise on a tile, fade-in, blinking text).
- Effects are drawn every frame, count down, and are removed when expired.

### US-32 Save and load the game
As a player, I want to save my progress and load it later, so that I do not have to replay the whole game.

**Acceptance criteria**
- A key press writes the complete game state to a JSON file.
- Another key press restores the game state from that file.
- After loading, position, health, coins, inventory, level and enemies match the saved state.


### US-34 Standalone executable
As a player without Python, I want to start the game as an executable, so that I can play it easily.

**Acceptance criteria**
- An executable is built with PyInstaller including the tile images and any sound and image files.
