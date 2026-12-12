#!/usr/bin/env python3
"""One-line entry for the make.fun 'Restart Required' popup competition."""

import os

LINE = "Restart required: your 40 unsaved tabs, 98%-filled form, and mystery audio tab will now be sacrificed to move a settings icon 2 pixels left. [Restart now] ['Later' is decorative]"


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
