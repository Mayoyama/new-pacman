"""Loads the game settings, replacing bad values with defaults."""

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, NamedTuple

MIN_LEVELS = 10
MAZE_SIZE_LIMITS = (10, 10, 24)
DEFAULT_HIGHSCORES_FILENAME = "high_scores.json"
# Each entry is (default, minimum, maximum)
INTEGER_SETTINGS = {
    "first_level_seed": (42, 1, 1000),
    "pacgums_to_cells_ratio": (75, 10, 100),
    "points_per_pacgum": (10, 1, 100),
    "points_per_super_pacgum": (40, 1, 400),
    "points_per_ghost": (200, 1, 800),
    "level_max_time": (90, 10, 600),
}


class LevelSize(NamedTuple):
    """Size of one level's maze, in cells."""

    width: int
    height: int


@dataclass(frozen=True)
class Config:
    """Game settings, playable with the defaults alone."""

    highscore_filename: str
    level_sizes: list[LevelSize]
    first_level_seed: int
    pacgums_to_cells_ratio: int
    points_per_pacgum: int
    points_per_super_pacgum: int
    points_per_ghost: int
    level_max_time: int


def load_config(path: Path) -> Config:
    """Load the settings from a JSON file with # comments.

    Args:
        path: Path of the config file.

    Returns:
        The settings, with defaults for anything missing or invalid.
    """

    raw_data = _read_json(path)
    integers = {
        key: _parse_number(raw_data, key, *limits)
        for key, limits in INTEGER_SETTINGS.items()
    }

    return Config(
        highscore_filename=_parse_highscore_filename(raw_data, path),
        level_sizes=_parse_level_sizes(raw_data),
        **integers,
    )


def _read_json(path: Path) -> dict[str, Any]:
    """Read a JSON object, ignoring lines that start with #.

    Args:
        path: Path of the config file.

    Returns:
        The JSON object, or an empty dict if it can't be read.
    """

    try:
        with path.open(encoding="utf-8") as f:
            lines = [
                "\n" if line.lstrip().startswith("#") else line for line in f
            ]

            raw_data = json.loads("".join(lines))

    except (ValueError, OSError, RecursionError) as e:
        print(f"Config error: {e}. Using defaults", file=sys.stderr)

        return {}

    if not isinstance(raw_data, dict):
        print(
            f"Config error: {path} does not contain a valid JSON object. "
            "Using defaults",
            file=sys.stderr,
        )

        return {}

    return raw_data


def _parse_highscore_filename(
    raw_data: dict[str, Any],
    path: Path,
) -> str:
    """Read the highscore filename.

    Args:
        raw_data: The whole JSON object.
        path: Path of the high score file.

    Returns:
        The filename, or its default if missing or not text.
    """

    name = raw_data.get("highscore_filename")

    if (
        isinstance(name, str)
        and re.fullmatch(r"[\w-]+\.json", name)
        and name.lower() != path.name.lower()
    ):
        return name

    print(
        "Config error: Invalid or missing highscore_filename. "
        f"Using default [{DEFAULT_HIGHSCORES_FILENAME}]",
        file=sys.stderr,
    )

    return DEFAULT_HIGHSCORES_FILENAME


def _parse_level_sizes(raw_data: dict[str, Any]) -> list[LevelSize]:
    """Read the level sizes, adding default levels if there are too few.

    Args:
        raw_data: The whole JSON object.

    Returns:
        At least MIN_LEVELS level sizes.
    """

    levels = raw_data.get("level_sizes")

    if not isinstance(levels, list):
        levels = []

    if len(levels) < MIN_LEVELS:
        print(
            f"Config error: level_sizes needs {MIN_LEVELS} levels. "
            "Creating new levels with default values",
            file=sys.stderr,
        )

        levels = levels + [{"width": 10, "height": 10}] * (
            MIN_LEVELS - len(levels)
        )

    sizes = []

    for level in levels:
        if not isinstance(level, dict):
            level = {}

        width = _parse_number(level, "width", *MAZE_SIZE_LIMITS)
        height = _parse_number(level, "height", *MAZE_SIZE_LIMITS)
        sizes.append(LevelSize(width, height))

    return sizes


def _parse_number(
    raw_data: dict[str, Any],
    key: str,
    default: int,
    min_allowed: int,
    max_allowed: int,
) -> int:
    """Read one integer, or its default if it is missing or invalid.

    Args:
        raw_data: The JSON object that should hold the integer.
        key: Name of the integer in raw.
        default: Value used if the one in raw is missing or invalid.
        min_allowed: Smallest allowed value.
        max_allowed: Largest allowed value.

    Returns:
        A usable integer.
    """

    value = raw_data.get(key)

    if type(value) is int and min_allowed <= value <= max_allowed:
        return value

    print(
        f"Config error: {key} is {value!r}, expected an integer between "
        f"{min_allowed} and {max_allowed}. Using {default}",
        file=sys.stderr,
    )

    return default
