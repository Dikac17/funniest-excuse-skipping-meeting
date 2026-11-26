#!/usr/bin/env python3
"""Funniest excuse for skipping a meeting — make.fun entry.

Writes exactly one line (<= 200 characters) to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I missed the meeting \u2014 my calendar and I had a long talk, "
    "and we both agreed this could have been an email."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    # Read back and verify what actually landed on disk.
    written = out.read_text(encoding="utf-8")
    assert written == line + "\n", "read-back mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 200


if __name__ == "__main__":
    main()
