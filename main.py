#!/usr/bin/env python3
"""Best AI Shorts Formula (route A: hook-first) for make.fun competition
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

Writes one formula text (280 chars, UTF-8, no trailing newline)
to /output/entry.txt.
"""

import os

ENTRY = (
    "HOOK 0-2s: phone 6:00 bal\u2191; 'Farmed overnight broke. What broke?' "
    "CAPS: 1-word bold low; $ yellow, risk red. "
    "BEATS 3-8 bal, 9-18 02:00/03:30/05:00 1 line; re-hook 05:00; "
    "19-24 fail; 25-30 bal; Tomorrow: recovered? "
    "TOOLS: gen, voice 1.5x, CapCut caps, cut/1.5s. Same locks/new loop"
)

ALTERNATE = (
    "HOOK 0-2s: phone 6:00 bal\u2193; 'Lost money overnight. Win it back?' "
    "CAPS: 1-word bold low; $ yellow, loss red. "
    "BEATS 3-8 bal, 9-18 02:00/03:30/05:00 1 line; re-hook 05:00; "
    "19-24 fail; 25-30 bal; Tomorrow: recovered? "
    "TOOLS: gen, voice 1.5x, CapCut caps, cut/1.5s. Same locks/new loop"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
