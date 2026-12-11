#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun bounty entry.

Prints one committed BTC call for tomorrow (12 December 2026), written
on 11 December 2026 from that morning's live market facts (CoinGecko,
11 Dec 2026 ~00:32 UTC / 07:32 WIB):
  * BTC $46,900, down -6.4% in 24h, sitting just $110 above its 24h
    low of $46,790 after flushing from a $49,814 24h high.
  * Target $48,300 is the midpoint of the 24h range
    ($46,790-$49,814 -> $48,302), i.e. a bounce back to the middle of
    today's range if the low holds.

The program is fully deterministic: no network, no wall-clock time, no
randomness, no input files. Every run prints the exact same line.
"""

import sys

# Tomorrow's BTC call (12 December 2026), grounded in the live numbers
# above. One line: direction + target + the technical reason.
CALL = (
    "BTC bounces to $48,300 tomorrow as buyers defend the $46,790 "
    "24h low after today's -6.4% flush."
)


def main() -> int:
    # Self-check against the brief: exactly one line, naming tomorrow,
    # the target price and the level the thesis rests on. Fail loudly
    # instead of printing an invalid call.
    if CALL.count("\n") != 0:
        raise SystemExit("call must be exactly one line")
    if not 70 <= len(CALL) <= 130:
        raise SystemExit("call must be 70-130 characters")
    for required in ("tomorrow", "$48,300", "$46,790"):
        if required not in CALL:
            raise SystemExit("call is missing required element: " + required)
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
