#!/usr/bin/env python3
"""Copy this folder's entry.png to /output/entry.png.

Standard library only. No network, no randomness, no timestamps.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(DST)


if __name__ == "__main__":
    main()
