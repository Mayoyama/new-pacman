from enum import Enum

from .config import Config
from .game_constants import STARTING_LIVES, FRAMES_PER_SECOND
from .level import Level


class GameOver(Enum):
    """How a game ended."""

    VICTORY = "victory"
    DEFEAT = "defeat"


class Game:
    """One playthrough, from the first level to the last."""

    def __init__(self, config: Config) -> None:
        """Start a game on the first level.

        Args:
            config: The game settings.
        """

        self.config = config
        self._level_index = 0
        self.level = Level(
            self.config.level_sizes[self._level_index],
            self.config.pacgums_to_cells_ratio,
            self.config.first_level_seed,
        )

        self._lives = STARTING_LIVES
        self._score = 0

        self._frames_per_level = FRAMES_PER_SECOND * self.config.level_max_time
        self._frames_left = self._frames_per_level

        self.game_over: GameOver | None = None

    @property
    def score(self) -> int:
        """The points earned so far."""

        return self._score

    @property
    def lives(self) -> int:
        """The number of lives pacman has."""

        return self._lives

    @property
    def seconds_left(self) -> int:
        """The time left to finish the level, in seconds."""

        return self._frames_left // FRAMES_PER_SECOND

    def update_game(self) -> None:
        """Advance the game by one frame."""

        if self.game_over:
            return

        gums = self.level.gums

        if not gums.pacgums and not gums.super_pacgums:
            self._level_index += 1

            if self._level_index >= len(self.config.level_sizes):
                self.game_over = GameOver.VICTORY

                return

            self.level = Level(
                self.config.level_sizes[self._level_index],
                self.config.pacgums_to_cells_ratio,
            )

            self._frames_left = self._frames_per_level

            return

        self._frames_left -= 1

        if self._frames_left <= 0:
            self._frames_left = self._frames_per_level
            self.lose_life()

            return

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

    def lose_life(self) -> None:
        """Take one life, then respawn Pac-Man or end the game."""

        self._lives -= 1

        if self._lives <= 0:
            self.game_over = GameOver.DEFEAT
        else:
            self.level.respawn_player()
