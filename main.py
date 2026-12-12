"""A pack of instant noodles reviews its owner's 2am life choices.

The noodle packet gives its person two stars: boiled at 2:17am as
the third packet this week and eaten from an unwashed mug, it notes
that it expired in March yet still makes better life choices than
its owner. This program writes that one line to /output/entry.txt;
a different output path may be passed as the first argument for
local testing.
"""

import os
import sys

REVIEW = (
    "Two stars, would not be boiled again: 2:17am, your third packet "
    "this week, eaten from Tuesday's unwashed mug \u2014 I expired in "
    "March and I'm still making better life choices than you."
)


def main() -> None:
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
