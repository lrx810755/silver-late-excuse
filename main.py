"""One-line excuse for being late, entered in the make.fun bounty."""

import os

# Angle: a small, believable domestic standoff with a cat, told dry.
# The line is 122 characters, under the 140-character gate.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
FIRST = "Sorry I'm late — my neighbor's cat fell asleep on my car keys, "
SECOND = "and waking her felt like a crime I'd have to explain twice."
LINE = FIRST + SECOND


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
