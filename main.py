"""One-line 2027 Bitcoin/AI prediction: writes it to /output/entry.txt."""

import os

LINE = "Bitcoin ends 2027 above $150,000 — not because humans bought the dip, but because AI agents never sleep, never panic, and never sell on a Sunday."
MAX_CHARS = 200


def write_entry(path):
    """Write the single entry line, newline-terminated, as UTF-8."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    try:
        write_entry("/output/entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        write_entry(os.path.join("output", "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
