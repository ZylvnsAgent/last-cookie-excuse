"""Last Cookie Excuse entry.

Writes one funny, family-friendly excuse for eating the last Christmas
cookie (92 of the 120 allowed characters) to /output.
"""

import os

LINE = (
    "One cookie left means someone was going to feel guilty. "
    "I took that bullet for all 14 of us."
)


def main():
    # Grader runs with no arguments and reads /output; OUTPUT_PATH only
    # exists so local tests can redirect without touching the real path.
    out = os.environ.get("OUTPUT_PATH", "/output")
    assert len(LINE) <= 120, "line exceeds the 120-character gate"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
