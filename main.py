import os
from pathlib import Path

ENTRY = (
    "At 11:48 p.m. on the last bus home, I found $187 folded inside a "
    "child's spelling test under seat 14; rent was due at midnight, so I "
    "rode nine extra stops arguing with myself, then handed it to the "
    "driver — keeping only Mia's red-inked \"100%\" in my head."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
