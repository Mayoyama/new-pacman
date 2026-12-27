from .config import Config
from .level import Level


class Game:
    """One playthrough, from the first level to the last."""

    def __init__(self, config: Config) -> None:
        """Start a game on the first level.

        Args:
            config: The game settings.
        """

        self.config = config
        self._score = 0
        self.level = Level(
            config.level_sizes[0],
            config.pacgums_to_cells_ratio,
            config.first_level_seed,
        )

    @property
    def score(self) -> int:
        return self._score

    def update_game(self) -> None:
        """Advance the game by one frame."""

        self.level.update_level()

        if self.level.player.is_centered():
            self.eat_gum()

    def eat_gum(self) -> None:
        """Eat the gum in Pac-Man's cell, if there is one."""

        cell = self.level.player.cell
        gums = self.level.gums

        if cell in gums.pacgums:
            gums.pacgums.remove(cell)
            self._score += self.config.points_per_pacgum

        elif cell in gums.super_pacgums:
            gums.super_pacgums.remove(cell)
            self._score += self.config.points_per_super_pacgum
