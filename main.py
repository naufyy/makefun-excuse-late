"""One line: the funniest excuse for being late.

Writes the winning line to /output/entry.txt.
"""

import os

TEXT = "Sorry I'm late \u2014 my bike lock forgot its own combination, so I waited while it remembered."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # One line, no trailing newline: the gate counts 1-200 characters.
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()
