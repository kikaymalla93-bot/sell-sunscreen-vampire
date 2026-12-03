"""Sell Sunscreen to a Vampire (make.fun one-liner).

Writes a single selling line to /output/entry.txt. The line must be
1-199 characters, a single line, and unmistakably sell sunscreen to
a vampire. A guard enforces the length limit before writing.
"""

import os

ENTRY = (
    "You've outlived empires, hunters, and three ex-wives -- "
    "don't let a sunny Tuesday be the thing that finally gets you. "
    "SPF 100: immortality's missing ingredient."
)

MAX_CHARS = 199


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, must be 1-{MAX_CHARS}"
    )
    assert "vampire" in line.lower() or "immortal" in line.lower(), (
        "entry must name the vampire"
    )
    assert "SPF" in line, "entry must name the sunscreen"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    print(line)
    print(f"({len(line)} characters -> {out_path})")


if __name__ == "__main__":
    main()
