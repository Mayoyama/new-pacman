"""Game logic: settings, maze and rules."""

from .config import Config, load_config
from .maze_generation import find_start_cell, generate_grid

__all__ = [
    "Config",
    "load_config",
    "find_start_cell",
    "generate_grid",
]
