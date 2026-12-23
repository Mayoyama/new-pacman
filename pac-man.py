import sys
from pathlib import Path
from pacman.game import (
    load_config,
    Config,
    generate_grid,
    find_start_cell,
)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(
            "Too many argument(s). Usage: \nuv run pac-man.py config.json",
            file=sys.stderr,
        )

        sys.exit(1)

    try:
        config_path = Path(sys.argv[1])

    except (ValueError, IndexError, OSError):
        print(
            "Missing or invalid arguments: {e}. Usage \n"
            "uv run pac-man.py config.json",
            file=sys.stderr,
        )

        sys.exit(1)

    config: Config = load_config(config_path)

    size = config.level_sizes[0]
    grid = generate_grid(size.width, size.height, config.first_level_seed)
    start = find_start_cell(grid)

    print(grid)
    print(start)
