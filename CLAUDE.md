# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Dungeon Explorer: a 2D tile-based dungeon game in Python, built step by step from the user stories in `backlog.md` (tutorial: https://www.academis.eu/dungeon_explorer/). Stories are done one at a time. Do only the story or step the user asks for, and don't jump ahead to later backlog items.

**Language:** commit messages and all code comments/docstrings are in English.

**Commits:** short, imperative, one topic per commit (e.g. `Move tiles folder next to main.py`). Never add `Co-Authored-By` or any other mention of Claude/AI to commits or PRs.

## Commands

Environment is managed by uv (Python 3.15, pinned via `requires-python` in `pyproject.toml`).

```bash
uv sync                          # install deps (incl. dev group)
uv run main.py                   # run the game (opens an OpenCV window; WASD to move, Q to quit)
uv run hello.py                  # environment smoke test
uv run pytest                    # all tests (tests/, repo root is on pythonpath)
uv run pytest tests/test_hello.py::test_greeting_mentions_game_and_python_version   # single test
uv run ruff check --fix .        # lint (rules: E, F, I, B, UP; line length 100)
uv run ruff format .             # format
uv run ty check                  # type check
uv run prek run --all-files      # run all git hooks (ruff, ruff format, ty, pytest)
```

The same checks run in GitHub Actions (`.github/workflows/ci.yml`) with `uv sync --locked`. After changing dependencies, update `uv.lock` with `uv add`/`uv lock`.

## Architecture

There are two layers. Keep them separate:

- **`game.py`: game logic, with no graphics or OpenCV.** Pydantic models: `DungeonGame` (status, player `x`/`y` in tile coordinates, a queue of `moves`) and `Move` (an animated tile sliding from `from_x/from_y` at `speed_x/speed_y` pixels per frame, with an optional `finished(game)` callback). `start_game()` builds the initial state. `move_player(game, direction)` checks the target tile against `BLOCKING`, updates `x`/`y` at once and queues a `"player"` `Move` whose `finished` callback is `arrive(game)`: effects of reaching a tile (e.g. secret door triggers) go in `arrive`, so they happen when the slide ends, not on key press. Map: `level` is a list of rows of single-character symbols, mapped to images by `TILE_IMAGES` in `main.py`. New game rules (walls, items, monsters, levels) go here, so they stay testable without a window.
- **`main.py`: rendering and input engine (OpenCV and numpy).** Main loop: `draw` → `clean_moves` → `handle_keyboard` → `move_player`. Logic communicates animations by appending `Move` objects to `game.moves`. `draw` drains them into a local `moves` list, animates them frame by frame, and `clean_moves` drops finished ones after one tile (`TILE_SIZE` px) and fires their `finished` callback. Player input is ignored while a `"player"` move is animating.

Tiles: `read_images()` loads every `*.png` in `TILE_PATH` (the `tiles/` folder next to `main.py`) into a dict keyed by filename without extension (e.g. `images["player"]`). Each image is upscaled 2× (32→64 px) via `np.kron`. The screen is 640×640 = 10×10 tiles. Only top-level PNGs in `tiles/` are loaded; subfolders (`animation/`, `dungeon/`, `monster/`, …) are not. `tests/test_prototype.py` imports `main`, which needs OpenCV's system libs (`libgl1`) on Linux CI.
