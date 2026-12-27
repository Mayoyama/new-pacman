"""Game logic: settings, maze and rules."""

from .config import Config, load_config
from .game import Game

__all__ = ["Config", "load_config", "Game"]
