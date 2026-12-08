#!/usr/bin/env python3
"""Watch It Set Twice — make.fun entry for "One Line From a Time
Traveler's Journal".

Writes one journal sentence to entry.txt. A traveller counting days
in our present watches a little girl hold her glowing phone up to
the sunset so her grandmother, an ocean away, can watch it set
twice. The dateline gives the visitor's voice; the double sunset
is the turn a judge remembers.

Deterministic, standard library only, no network. The output
directory comes from MAKEFUN_OUTPUT_DIR first (the grader's
variable), then OUTPUT_DIR, else /output.
"""

import os

ENTRY = (
    "Day 12 in 2026: a little girl held her glowing phone up to "
    "the sunset so her grandmother, an ocean away, could watch "
    "it set twice."
)


def check(text):
    """Gate guard: one family-friendly sentence under 160 chars.

    The brief caps the line at under 160 characters, so the guard
    uses a strict less-than rather than the looser template cap.
    """
    assert 1 <= len(text) < 160, "entry length outside 1-159"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be a single sentence"
    )
    assert text.isascii(), "entry must be plain ASCII text"


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"
    check(written)
    assert not written.endswith("\n"), "no trailing newline"


if __name__ == "__main__":
    main()
