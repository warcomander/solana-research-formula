#!/usr/bin/env python3
"""Write the Daily Solana Research Formula entry to $MAKEFUN_OUTPUT/entry.txt.

No network, clock, or randomness: fully deterministic.
"""

import os

ENTRY_TEXT = "Daily Solana research formula - Airflow DAG 07:00 UTC. 1) COLLECT: Helius (transfers), Birdeye (price, volume, holders), DexScreener (new pairs, trending), Dune (TVL, fees), LunarCrush (sentiment). 2) SCORE 0-10: volume >3x 7d median; whale tx >$250k; holders +5%/day; RugCheck <30; mentions >2 SD vs 30d mean. 3) GLM briefs top 5; none >=7 -> brief only. 4) ALERT: >=8 -> Telegram now; 5-7 -> Slack 18:00 UTC digest; Redis dedupe 6h per token+signal; 5/day cap. 5) HARDEN: Birdeye 1 RPS + DexScreener 60/min, retry 3x, 5m cache, missing feed: skip+log, 3 failed runs -> PagerDuty, $5/day cap."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
