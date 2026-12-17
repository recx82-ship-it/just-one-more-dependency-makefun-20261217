"""Just One More Dependency — one-line excuse entry.

Revision note: revised after the draft test run — cut the generic
"writing it myself is hard" setup, gave the transitive chain a
specific absurd headcount, and landed the punchline on
node_modules feeling spacious, so the bloat itself is the joke.
"""

import os

MAX_CHARS = 200

LINE = (
    "It's only a three-line helper — the other 437 packages are just "
    "its transitive emotional-support dependencies, and node_modules "
    "was feeling spacious."
)


def main() -> None:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")

    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
