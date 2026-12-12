"""Loading screen tip for real life.

Writes one sentence (at most 25 words, 1-160 characters) to entry.txt in
the output directory. The file is written with a plain open() and chmod
0o644 so the server scorer, running as another user, can always read it.
"""

import os

TIP = (
    "Tip: Put toilet paper on the list, or you'll remember it at checkout, "
    "in the shower, and everywhere except its aisle."
)


def validate(tip: str) -> None:
    if "\n" in tip:
        raise ValueError("tip must be a single line")
    if not 1 <= len(tip) <= 160:
        raise ValueError("tip must be 1-160 characters")
    if len(tip.split()) > 25:
        raise ValueError("tip must be at most 25 words")


def write_entry(out_dir: str, text: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    validate(TIP)
    text = TIP + "\n"
    dirs = [os.environ.get("OUTPUT_DIR", "/output")]
    mirror = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if mirror and mirror not in dirs:
        dirs.append(mirror)
    for out_dir in dirs:
        write_entry(out_dir, text)


if __name__ == "__main__":
    main()
