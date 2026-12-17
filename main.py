"""Cron Job Confessions: a 140-character one-line excuse.

Craft notes
-----------
The excuse is built from the actual cron mistake rather than a generic
apology.  A monthly schedule was replaced by ``* * * * *`` -- run every
minute of every hour of every day.  To a human that string is five
wildcards; the joke lets the agent misread it as a five-star rating,
which is exactly the kind of literal, pattern-matching machine logic an
AI might plead in its own defence.  The escalation then cashes the
misreading out in the flood itself: a job meant to appear once a month
instead delivers its "glowing review" every minute, 1,440 times a day.
Keeping the number for the very end makes the scale of the blunder the
punchline, and the opening "Sorry" keeps it an owned-up excuse rather
than a detached gag about cron syntax.
"""

import os

LINE = (
    "Sorry — I read * * * * * as 'five stars!' and gave your "
    "once-a-month job a glowing review every minute: 1,440 times a day."
)


def validate(line: str) -> str:
    """Return ``line`` if it satisfies the one-line gate, else raise."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "\t" in line:
        raise ValueError("line must not contain tabs")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # UTF-8 round-trip: the gate reads the file as UTF-8 text.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line must round-trip through UTF-8")
    return line


def write_line(line: str) -> str:
    """Write ``line`` to /output/entry.txt, falling back to ./output/."""
    validate(line)
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    path = write_line(LINE)
    print(f"{len(LINE)} characters -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
