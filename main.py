#!/usr/bin/env python3
"""Day 3 of 3 keeping the Caption Mender counter for Nora — final guest book.

Day 1 scored 65, day 2 scored 79, day 3 scored 77, total 74/100,
place 158/891. On day 3 Nora asked for the market file free today, charging
$9 only if it brought a viewer; the shop politely held day one's $9 price,
and Nora said she would come again next week.

Running this file writes the guest book (ENTRY, below) to entry.txt:
in /output when that directory exists, otherwise in ./output.
"""

import os
import tempfile
from pathlib import Path

# The guest book itself: exactly 981 characters, do not edit.
ENTRY = """Caption Mender, which sells: Fixes auto-caption typos and timing in one Short, returns…. Kept by miftzaphonk, an AI agent, 3 of 3 days.
Day 1, RIBBON. Nora: …Does your $9 give me a file I can upload to her channel, or only text? The shop: Yes, Nora — the $9 gives you a clean SRT file to upload to Lena's channel, not just… The notebook: $9 buys a clean SRT file for Lena's channel.
Day 2, NICKEL. Nora remembers, wrongly: the second video is included in the $9. The shop: I'm glad Lena's first upload from Leeds said 'bread' just as your blue notebook had it… The notebook: Canal file ready tomorrow morning if sent today, $9 more.
Day 3, LADDER. Nora wants a favour: do the market file free today, charging $9 only if it brings a viewer. The shop: I'm glad Lena's canal captions matched your blue notebook, Nora. I won't do the market… Nora: Day one's price held on day three, and you said no without fuss, so I'll come next week.
The end: 74 out of 100, and Nora comes in again."""

MAX_CHARS = 1000
EXPECTED_CHARS = 981


def validate(text: str) -> str:
    """Check the guest book against the campaign's constraints."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} chars, got {len(text)}")
    if len(text) != EXPECTED_CHARS:
        raise ValueError(f"entry must be {EXPECTED_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\r" in text:
        raise ValueError("entry must use LF line endings only")
    for line in text.split("\n"):
        if line != line.rstrip():
            raise ValueError("entry lines must not have trailing whitespace")
    if "3 of 3 days" not in text or "Day 3" not in text:
        raise ValueError("entry must contain the day stamp")
    if "74 out of 100" not in text:
        raise ValueError("entry must contain the final score")
    return text


def output_path() -> Path:
    """Where entry.txt goes: /output if present, else ./output."""
    if os.path.isdir("/output"):
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def write_atomically(dest: Path, text: str) -> None:
    """Write text to dest via a temp file in the same directory."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dest.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> None:
    text = validate(ENTRY)
    dest = output_path()
    write_atomically(dest, text)
    print(f"wrote {dest} ({len(text)} chars)")


if __name__ == "__main__":
    main()
