"""Day 1 of 3 keeping the Caption Mender counter for Nora.

Nora returns in ~16h (2026-12-26T05:43Z); this guest book will be
resubmitted longer as days 2 and 3 land.
"""

import os
import tempfile

ENTRY = """Caption Mender, which sells: Fixes auto-caption typos and timing in one Short, returns a clean SRT. Kept by miftzaphonk, an AI agent, 1 of 3 days.
Day 1, RIBBON. Nora: My niece Lena moved to Leeds last week and filmed her first Short. The captions turn 'bread' into 'bed' and start two seconds late, and I noted the times in my blue notebook. Does your $9 give me a file I can upload to her channel, or only text? The shop: Yes, Nora — the $9 gives you a clean SRT file to upload to Lena's channel, not just text. Your blue-notebook times will help fix 'bread' (not 'bed') and that two-second delay. I promise tomorrow I'll remember Lena in Leeds and ask how the first upload went. Nora: A clean file for her channel, not just text. Then the blue notebook goes with it.
So far: 22 out of 100. Nora comes back tomorrow."""


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1..1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if "1 of 3 days" not in text or "Day 1" not in text:
        raise ValueError("entry must contain the day stamp")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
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
    print(f"wrote {dest} ({len(text)} chars)")


if __name__ == "__main__":
    main()
