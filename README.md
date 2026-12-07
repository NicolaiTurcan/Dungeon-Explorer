# Dungeon Explorer

A 2D tile-based dungeon game in Python, built step by step from the user stories in [backlog.md](backlog.md).
Based on the [Dungeon Explorer tutorial](https://www.academis.eu/dungeon_explorer/) by academis.eu.

## Run

Requires [uv](https://docs.astral.sh/uv/). It installs Python 3.15 and all dependencies automatically.

```bash
uv sync
uv run main.py
```

Controls: `W` `A` `S` `D` to move, `Q` to quit.

## Development

```bash
uv run pytest               # tests
uv run ruff check .         # lint
uv run ruff format .        # format
uv run ty check             # type check
uv run prek install         # enable pre-commit hooks (once)
```

The same checks run on GitHub Actions for every push and pull request.

Architecture: [class diagram](docs/class-diagram.md) of the core game classes.

## License

- Code: [MIT](LICENSE)
- Tile graphics: CC0, from Crawl Stone Soup, see [tiles/ART_LICENSE.txt](tiles/ART_LICENSE.txt).
