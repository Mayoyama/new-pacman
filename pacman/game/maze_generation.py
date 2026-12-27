"""Builds mazes with the external mazegenerator package."""

import io
from collections.abc import Generator
from contextlib import contextmanager, redirect_stdout

from mazegenerator import MazeGenerator
from .game_constants import CLOSED_CELL_VALUE


SIZE_WARNING = "maze is too small to add '42'"


@contextmanager
def _hide_size_warning() -> Generator[None]:
    """Hide the generator's size warning, but print its other messages."""

    captured_io = io.StringIO()
    try:
        with redirect_stdout(captured_io):
            yield
    finally:
        for line in captured_io.getvalue().splitlines():
            if SIZE_WARNING not in line:
                print(line)


def generate_grid(width: int, height: int, seed: int = 0) -> list[list[int]]:
    """Generate a maze that suits Pac-Man.

    Args:
        width: Number of columns.
        height: Number of rows.
        seed: Seed for a repeatable maze, or 0 for a random one.

    Returns:
        The wall value of each cell, indexed as grid[row][col].
    """

    with _hide_size_warning():
        generator = MazeGenerator(
            size=(width, height),
            perfect=False,
            seed=seed,
        )

        grid: list[list[int]] = generator.maze

        return grid


def find_start_cell(grid: list[list[int]]) -> tuple[int, int]:
    """Find the middle cell, or the cell to its left if it's closed.

    Args:
        grid: The wall value of each cell, indexed as grid[row][col].

    Returns:
        The (row, col) of the start cell.
    """

    mid_r, mid_c = len(grid) // 2, len(grid[0]) // 2

    if grid[mid_r][mid_c] != CLOSED_CELL_VALUE:
        return (mid_r, mid_c)

    return (mid_r, mid_c - 1)
