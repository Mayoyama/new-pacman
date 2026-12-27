"""Moves characters through the maze."""

from enum import Enum

from .game_constants import CELL_SIZE


class Direction(Enum):
    """A direction, as (row step, column step, wall value)."""

    UP = (-1, 0, 1)
    RIGHT = (0, 1, 2)
    DOWN = (1, 0, 4)
    LEFT = (0, -1, 8)


def can_move(
    grid: list[list[int]],
    cell: tuple[int, int],
    direction: Direction,
) -> bool:
    """Check whether a cell is open in a direction.

    Args:
        grid: The wall value of each cell, indexed as grid[row][col].
        cell: The (row, col) to move from.
        direction: The direction to move in.

    Returns:
        True if there is no wall in the way.
    """

    row, col = cell
    wall = direction.value[2]

    return not grid[row][col] & wall


def next_cell(cell: tuple[int, int], direction: Direction) -> tuple[int, int]:
    """Find the neighbouring cell in a direction.

    Args:
        cell: The (row, col) to move from.
        direction: The direction to move in.

    Returns:
        The (row, col) of the neighbour.
    """

    row, col = cell
    row_step, col_step, _ = direction.value

    return (row + row_step, col + col_step)


class Movement:
    """Movement logic for both pacman and ghosts."""

    def __init__(self, cell: tuple[int, int], speed: int) -> None:
        """Place the character on the centre of a cell.

        Args:
            cell: The (row, col) to start on.
            speed: Pixels moved per frame. CELL_SIZE must be a multiple of it.
        """

        row, col = cell
        self.x = col * CELL_SIZE + CELL_SIZE // 2
        self.y = row * CELL_SIZE + CELL_SIZE // 2
        self.speed = speed
        self.direction: Direction | None = None
        self.queued_direction: Direction | None = None

    @property
    def cell(self) -> tuple[int, int]:
        """The (row, col) the character is in."""
        return (self.y // CELL_SIZE, self.x // CELL_SIZE)

    def is_centered(self) -> bool:
        """Check whether the character is exactly on a cell's centre.

        Returns:
            True if it is on the centre.
        """

        middle = CELL_SIZE // 2

        return self.x % CELL_SIZE == middle and self.y % CELL_SIZE == middle

    def update_position(self, grid: list[list[int]]) -> None:
        """Move one frame, turning or stopping only on a cell's centre.

        Args:
            grid: The wall value of each cell, indexed as grid[row][col].
        """

        if self.is_centered():
            self.choose_direction(grid)

        if self.direction:
            row_step, col_step, _ = self.direction.value
            self.x += col_step * self.speed
            self.y += row_step * self.speed

    def choose_direction(self, grid: list[list[int]]) -> None:
        """Take the queued direction if it is open, or stop at a wall.

        Args:
            grid: The wall value of each cell, indexed as grid[row][col].
        """

        if self.queued_direction and can_move(
            grid,
            self.cell,
            self.queued_direction,
        ):
            self.direction = self.queued_direction

        elif self.direction and not can_move(
            grid,
            self.cell,
            self.direction,
        ):
            self.direction = None
