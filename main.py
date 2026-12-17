"""The Pillow's Alibi one-liner entry.

The pillow's defence for making you late: it only whispered five
more minutes; the alarm can testify about the thread-count cloud.
"""

import os

LINE = (
    "I whispered five more minutes; the alarm can testify I was "
    "held hostage by a 600-thread-count cloud."
)


LIMIT = 160


def check(line):
    # Gate is 1-160 UTF-8 characters, not only whitespace; the judge reads
    # one line, so refuse anything blank, multi-line or over the cap rather
    # than writing an entry that scores zero. The alibi as shipped is 100
    # characters.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("alibi must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"alibi is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
