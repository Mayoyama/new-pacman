import sys
from pathlib import Path
from pacman.game import (
    load_config,
    Config,
    Game,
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

    try:
        game = Game(config)
    except Exception as e:
        print(f"Error generating maze: {e}", file=sys.stderr)

        sys.exit(1)

    print(game.level.grid)
    print(game.level.start)
