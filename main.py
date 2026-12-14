"""What your phone battery really thinks of you.

A battery on its last 3% delivers its verdict: it warned its owner
at 10%, 5%, and 3%, and was ignored for a self-improvement video.
"""

import os

LINE = (
    "You ignored my 10%, 5%, and 3% warnings to finish a video "
    "called 'Why You Procrastinate' — we're both dying here."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
