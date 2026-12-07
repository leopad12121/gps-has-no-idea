#!/usr/bin/env python3
"""GPS one-liner entry: writes a single joke line, spoken by a GPS unit
to a driver who is completely lost, to /output/entry.txt."""

import os

LINE = "Turn left at the cow. I don't know why there's a cow. I'm as lost as you are."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
