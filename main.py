"""A house cat resigns over a seven-minute breach of contract."""

import os
from pathlib import Path

# Formal register, feline grievance: dinner was promised at six,
# and management's idea of punctuality is the final insult.
RESIGNATION = (
    "Dear Human, I hereby resign: dinner was promised at six, and "
    "management calling 6:07 'basically on time' is a breach of contract."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(letter: str) -> str:
    if "\n" in letter or not letter.strip():
        raise ValueError("one line, left on the counter")
    if len(letter) > MAX_CHARS:
        raise ValueError(f"{len(letter)} chars; gate is {MAX_CHARS}")
    if len(letter.split()) > MAX_WORDS:
        raise ValueError(f"{len(letter.split())} words; brief is {MAX_WORDS}")
    if "resign" not in letter or "Dear Human" not in letter:
        raise ValueError("it must read as a formal resignation")
    if "6:07" not in letter:
        raise ValueError("the seven minutes are the whole case")
    return letter


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(RESIGNATION) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
