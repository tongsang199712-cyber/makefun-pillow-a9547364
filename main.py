"""Your Pillow Texts You at Midnight: one pillow-voiced line, written to /output/entry.txt."""

import os

ENTRY = "Midnight check: you've flipped me for the cool side three times and drooled on every side — commit, coward."


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside gate 1-140"
    assert text.endswith("."), "entry must finish with a period"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
