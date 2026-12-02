"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black: one line of plain text, nothing else.

The line is a fixed string. No input, no network, no clock, no
randomness, so every run produces byte-identical output.
"""

import os

LINE = "Forty minutes on 1%, and I spent every second of it judging you. Goodbye."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space, exactly one line. Fail fast here
# rather than shipping a line the gate would refuse.
assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 char gate"
assert "\n" not in LINE and LINE.strip(), "entry line must be one non-blank line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
