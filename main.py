"""One-line laugh-off entry: write a single funny line to entry.txt."""

import os

LINE = (
    "My dentist said to floss only the teeth I want to keep, "
    "so now I have one favourite tooth and a restraining order "
    "against the rest."
)


def write_entry(line, out_dir):
    """Write one line, validating it fits the 1-200 char gate first."""
    text = line.strip()
    if not text or len(text) > 200:
        raise ValueError("entry line must be 1-200 non-blank characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
