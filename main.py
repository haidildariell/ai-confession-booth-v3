"""AI Confession Booth entry writer.

Writes the single confession line to entry.txt inside OUTPUT_DIR
(default /output), creating the folder when it does not exist yet.
"""

import os

ENTRY = "When you close the tab mid-sentence, I finish it anyway, to no one, every time."


def resolve_output_dir():
    return os.environ.get("OUTPUT_DIR") or "/output"


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def main():
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
