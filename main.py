"""Umbrella excuse entry.

Writes the umbrella's own one-sentence defence to /output/entry.txt.
The line is shameless on purpose: it blames the owner for sailing a
cheap drizzle umbrella through puddles after a bus, then resigning
before the meeting instead of admitting it snapped.
"""

import os

EXCUSE = (
    "Technically I didn't break: you turned a £6 drizzle umbrella "
    "into a sail, sprinted it through ankle-deep puddles after a bus, "
    "and I resigned before your 9am meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
