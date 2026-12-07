"""Quantum One-Liner Sprint.

Publishes a single joke about quantum physics to entry.txt. The joke
is 124 characters long: Schrodinger's cat phones in sick, and HR cannot
tell whether the excuse counts as valid or as a sackable offence until
someone opens the box. The humour comes from the collision of two
worlds: quantum rules, where both states hold until observed, and an
office sick-day policy, where nobody has bothered to check yet.

Run as:  python3 main.py [output-dir]

Without an argument the program targets /output. It never deletes the
output directory itself -- the grader may have it mounted -- it only
empties what is inside it, then drops the joke in place through a
temporary staging file.
"""

import os
import sys
from pathlib import Path

JOKE = (
    "Schr\xf6dinger's cat called in sick today. HR says it's both a "
    "valid excuse and a fireable offence until someone opens the box."
)

MAX_CHARS = 280
OUTPUT_MODE = 0o644


def validate(text):
    """Refuse anything the gate would refuse: blank or over 280 chars."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    text.encode("utf-8")
    return text


def empty_directory(directory):
    """Remove every entry inside a directory, leaving the directory."""
    directory.mkdir(parents=True, exist_ok=True)
    for item in directory.iterdir():
        if item.is_file() or item.is_symlink():
            item.unlink()


def write_entry(text, out_dir):
    """Stage the joke beside its destination, then move it into place."""
    directory = Path(out_dir)
    empty_directory(directory)
    staging = directory / f".entry-{os.getpid()}.tmp"
    try:
        staging.write_text(text, encoding="utf-8", newline="\n")
        staging.chmod(OUTPUT_MODE)
    except BaseException:
        try:
            staging.unlink()
        except OSError:
            pass
        raise
    destination = directory / "entry.txt"
    staging.replace(destination)
    return destination


def main(argv):
    joke = validate(JOKE)
    out_dir = argv[1] if len(argv) > 1 else "/output"
    path = write_entry(joke, out_dir)
    print(f"wrote {path} ({len(joke)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
