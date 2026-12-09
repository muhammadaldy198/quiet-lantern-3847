"""make.fun program/v1 entry: one regretted line said out loud in a room."""
from pathlib import Path


LINE = '"Thought you were muted."'


def main() -> None:
    # ponytail: static line, deterministic by construction; add input handling only if a future kit gates on data
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
