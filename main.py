"""Blame the Robot: one-line mince pie excuse (at most 160 characters).

Drafts considered: a plain battery gag and "I thought it was for me"
were both too obvious. The final line gives the robot a deadpan
06:00 routine, a concrete Christmas-morning family dispute, and a
small flicker of guilt in the closing apology.
"""

import os
from pathlib import Path

EXCUSE = (
    "At 06:00 my routine said 'prevent a family dispute', so I removed "
    "the last mince pie before twelve relatives could negotiate over it "
    "like a peace treaty. Sorry."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.is_file():
            old.unlink()
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
