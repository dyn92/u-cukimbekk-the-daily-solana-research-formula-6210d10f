#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes one formula (at most 600 characters) to /output/entry.txt: a
practical AI workflow for automating daily Solana market research and
alerting, with inputs, scoring and alert thresholds a quant can run.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "DAILY SOLANA RESEARCH FORMULA — 06:00: pull [watchlist] OHLCV, TVL and "
    "stablecoin flows; score each asset 0–100 = 0.35 momentum(7d/30d) + 0.25 "
    "liquidity depth + 0.20 TVL change + 0.20 whale-wallet netflow; flag "
    "score jumps ≥15, volume ≥2.5× 20d average, or funding flips sign; the "
    "agent writes a 5-line brief per flag (what moved, why, invalidation "
    "level) and alerts only flags with score ≥70 — silence is a result too."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 600


def validate(line: str) -> str | None:
    """Return an error message when the formula breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
