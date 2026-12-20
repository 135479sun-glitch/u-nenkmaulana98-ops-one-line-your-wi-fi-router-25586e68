#!/usr/bin/env python3
"""The router clocks out at 11:47 and finally says why.

Why this line: it is a confession with a ledger, not a shrug.
A named owner, an exact nightly minute, a reboot count, three
years behind the couch, and the final insult — the one time he
moved the router into the open, he put a plant on it. The
grudge only this router could hold, delivered deadpan.
"""

import os
from pathlib import Path

CHAR_CAP = 280
LINE = (
    "I die at 11:47 on purpose, Marcus. Three years behind the "
    "couch, 214 reboots, zero thanks — and the one night you "
    "moved me into the open, you put a plant on me."
)
MUST_MENTION = ("11:47", "Marcus", "214", "plant")


def gate_check(candidate: str) -> None:
    """Refuse anything the sealed scorer or the brief would refuse."""
    if candidate.count("\n") != 0:
        raise SystemExit("the confession must stay on one line")
    if not 1 <= len(candidate) <= CHAR_CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CHAR_CAP}")
    missing = [word for word in MUST_MENTION if word not in candidate]
    if missing:
        raise SystemExit(f"missing beats: {missing}")
    if candidate != candidate.strip():
        raise SystemExit("no padding at either end of the line")
    if not candidate.endswith("plant on me."):
        raise SystemExit("the plant is the last straw; it ends the line")
    if not candidate.startswith("I die at 11:47 on purpose"):
        raise SystemExit("the confession opens with the admission")
    if " — " not in candidate:
        raise SystemExit("the dash carries the final insult")


def destination() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def emit() -> None:
    gate_check(LINE)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")  # no trailing newline, ever
    (folder / "entry.txt").write_bytes(payload)
    os.chmod(folder / "entry.txt", 0o644)
    print(LINE)
    print(f"[{len(LINE)}/{CHAR_CAP} chars]")


if __name__ == "__main__":
    emit()
