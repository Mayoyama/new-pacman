"""Places the pacgums and super-pacgums of a level."""

import random

from .game_constants import CLOSED_CELL_VALUE


class Gums:
    """The cells that still hold a pacgum or a super-pacgum."""

    def __init__(
        self,
        grid: list[list[int]],
        start: tuple[int, int],
        ratio: int,
    ) -> None:
        """Place a super-pacgum in each corner and pacgums elsewhere.

        Args:
            grid: The wall value of each cell, indexed as grid[row][col].
            start: Pac-Man's starting (row, col), left empty.
            ratio: Percentage of the available cells that get a pacgum.
        """

        last_row = len(grid) - 1
        last_col = len(grid[0]) - 1

        self.super_pacgums = {
            (0, 0),
            (0, last_col),
            (last_row, 0),
            (last_row, last_col),
        }

        open_cells = [
            (row, col)
            for row in range(len(grid))
            for col in range(len(grid[0]))
            if grid[row][col] != CLOSED_CELL_VALUE
            and (row, col) != start
            and (row, col) not in self.super_pacgums
        ]

        count = len(open_cells) * ratio // 100

        self.pacgums = set(random.sample(open_cells, count))
