"""Entry for make.fun bounty "Sum up 5 December's world news in one image".

Writes one image to /output/entry.png. No network access. Deterministic:
the program only copies the bundled image file, so repeated runs write
identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")
OUTPUT = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
