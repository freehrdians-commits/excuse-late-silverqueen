"""Write the one-line excuse for being late to the grader's output file."""

import os

ENTRY = (
    "Sorry I'm late — Grandma called just to ask if I'd eaten, "
    "and hanging up first is illegal in three generations."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters. Fail loudly rather than
    # write an entry the scorer would refuse; no trailing newline, so
    # the file is exactly the one line (smaller bytes win exact ties).
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
