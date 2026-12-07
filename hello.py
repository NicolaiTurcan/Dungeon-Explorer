"""Smoke-test program: checks that the environment runs."""

import sys


def greeting() -> str:
    version = ".".join(map(str, sys.version_info[:3]))
    return f"Hello from Dungeon Explorer! (Python {version})"


def main() -> None:
    print(greeting())


if __name__ == "__main__":
    main()
