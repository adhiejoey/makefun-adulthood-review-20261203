"""Adulthood, reviewed in one sentence: ship the entry, checked.

The bounty asks for adulthood summed up in a single sentence, so
the whole submission is one file of text: entry.txt in this folder.
This script is the courier. It reads that sentence, confirms it
fits the bounty rules (between 1 and 160 characters, and no more
than 25 words), and delivers it unchanged into the directory the
make.fun harness names in MAKEFUN_OUTPUT_DIR.

Only the Python standard library is used -- pathlib for paths,
os for the environment, sys for exit codes -- so the script runs
with a bare Python 3 and no installs. The sentence is never
rewritten or trimmed here; if it does not fit, the run fails
loudly and nothing is delivered.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 160
MAX_WORDS = 25
ENTRY_NAME = "entry.txt"


def entry_path() -> Path:
    """Where the one-sentence review lives, next to this script."""
    return Path(__file__).resolve().parent / ENTRY_NAME


def read_entry() -> str:
    """Load the review sentence exactly as written."""
    return entry_path().read_text(encoding="utf-8")


def check_entry(sentence: str) -> list[str]:
    """Return a list of every rule the sentence breaks (empty = fine).

    Length and word count are both measured, and both are reported
    at once, so one failed run tells the author everything to fix.
    """
    faults = []
    if not sentence.strip():
        faults.append("the review must not be empty")
    elif len(sentence) > MAX_CHARS:
        faults.append(
            f"the review is {len(sentence)} characters, "
            f"but the limit is {MAX_CHARS}"
        )
    word_count = len(sentence.split())
    if word_count > MAX_WORDS:
        # Counting with split() also keeps the check honest about
        # extra spaces: they collapse instead of inflating the count.
        faults.append(
            f"the review has {word_count} words, "
            f"but the limit is {MAX_WORDS}"
        )
    return faults


def deliver(sentence: str) -> Path:
    """Write the checked sentence into the harness output folder."""
    target_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / ENTRY_NAME
    target.write_text(sentence, encoding="utf-8")
    return target


def main() -> int:
    sentence = read_entry()
    faults = check_entry(sentence)
    if faults:
        for fault in faults:
            print(f"error: {fault}", file=sys.stderr)
        return 1
    target = deliver(sentence)
    # Confirm the destination out loud; silent success hides mistakes.
    print(f"adulthood review delivered to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
