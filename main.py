"""Pitch a Game in One Line — entrypoint.

Writes the single pitch line to entry.txt in the output directory.
"""

import os
from pathlib import Path

TITLE = "LAST IN LINE"
PREMISE = "a heist game played entirely in queues"
BEATS = "cut the bank line, charm the bouncer, and never, ever reach the front of the DMV."
PITCH = f"{TITLE}: {PREMISE} — {BEATS}"


def main() -> None:
    if not 1 <= len(PITCH) <= 140:
        raise ValueError("pitch length out of range")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_bytes(PITCH.encode("utf-8"))
    except OSError:
        try:
            Path(__file__).resolve().parent.joinpath("entry.txt").write_bytes(
                PITCH.encode("utf-8")
            )
        except OSError:
            pass


if __name__ == "__main__":
    main()
