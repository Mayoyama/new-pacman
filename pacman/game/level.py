from .config import LevelSize
from .gums import Gums
from .movement import Movement
from .maze_generation import find_start_cell, generate_grid


class Level:
    """One level: its maze and, later, everything in it."""

    def __init__(
        self, size: LevelSize, pacgum_ratio: int, seed: int = 0
    ) -> None:
        """Build the level's maze.

        Args:
            size: Width and height of the maze, in cells.
            pacgum_ratio: Percentage of available cells to fill with pacgums.
            seed: Seed for a repeatable maze, or 0 for a random one.
        """

        self.grid = generate_grid(size.width, size.height, seed)
        self.start = find_start_cell(self.grid)
        self.player = Movement(self.start, speed=3)
        self.gums = Gums(self.grid, self.start, pacgum_ratio)

    def update_level(self) -> None:
        """Advance the level by one frame."""

        self.player.update_position(self.grid)

    def respawn_player(self) -> None:
        """Put Pac-Man back on the start cell."""

        self.player = Movement(self.start, speed=3)
