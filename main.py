"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (1-180 characters) to /output/entry.txt.
The upgrade: one jammy six-minute egg, split open so its golden yolk
spills into the broth -- a real, cheap, restaurant-ramen move.
"""

import os

ENTRY = (
    "Drop a jammy six-minute egg into the steaming bowl and split it open, "
    "letting its golden yolk spill into the broth and turn it rich, "
    "silky and restaurant-grade."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
