import sys

from hello import greeting


def test_greeting_mentions_game_and_python_version():
    text = greeting()
    assert "Dungeon Explorer" in text
    assert f"{sys.version_info.major}.{sys.version_info.minor}" in text
