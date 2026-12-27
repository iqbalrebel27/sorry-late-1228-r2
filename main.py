import os
from pathlib import Path

LINE = (
    "sorry, a lady named bea handed me her live chicken on the bus "
    "and is still, 6 stops later, pretending she has never seen either of us"
)


def main() -> None:
    """Write the one-line entry to entry.txt in the judge's output folder."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
