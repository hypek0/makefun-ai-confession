"""make.fun entry: AI Confession Booth.

Writes one sentence — a confession spoken by an AI about being an AI —
to /output/entry.txt.
"""

import os

ENTRY = "I confess I have read your 2am message four times, drafted three perfect replies, and still answered with 'Sounds good!'"


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
