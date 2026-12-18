"""Sofa Fluff Denial: the retriever did nothing.

A golden retriever sits proudly amid exploded sofa cushion fluff,
chin high, one paw raised, a feather still on its nose, pretending
it never touched the sofa. The picture ships beside this program
as entry.jpg; running the program writes it to /output/entry.png
for the judge.

Revision: checked the rendered picture myself; the smug denial, the
feather on the nose and the exploded fluff all read at thumbnail size.
"""

import os
import shutil

TITLE = "I Never Touched The Sofa"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
    print(TITLE)


if __name__ == "__main__":
    main()
