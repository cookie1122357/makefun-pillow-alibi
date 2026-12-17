"""The Pillow's Alibi one-liner entry.

The pillow's defence for making you late: it only whispered five
more minutes; the alarm can testify about the thread-count cloud.
"""

import os

LINE = (
    "I whispered five more minutes; the alarm can testify I was "
    "held hostage by a 600-thread-count cloud."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
