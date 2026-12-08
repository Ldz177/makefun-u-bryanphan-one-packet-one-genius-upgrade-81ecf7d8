"""One line: a six-and-a-half-minute egg turns a fifty-cent bowl of noodles
into fifteen dollars of theatre."""


import os
from pathlib import Path


LINE = (
    "Boil an egg for 6 minutes 30 seconds, "
    "peel it, halve it over the bowl, "
    "and let the jammy yolk bleed gold into the broth — "
    "fifty cents of noodles, fifteen dollars of theatre."
)


def main():
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
