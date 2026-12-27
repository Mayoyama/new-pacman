STARTING_LIVES = 3

FRAMES_PER_SECOND = 30
CELL_SIZE = 24
CLOSED_CELL_VALUE = 15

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
