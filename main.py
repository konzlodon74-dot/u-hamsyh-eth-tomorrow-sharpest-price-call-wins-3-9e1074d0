#!/usr/bin/env python3
import os

TEXT = (
    "ETH tomorrow: $3,184.00. "
    "Thesis: after three flat sessions sell-side volume is thinning while spot ETH ETF inflows stayed positive — that passive bid absorbs offers on dips, so price grinds up rather than spikes. "
    "Mechanism: dealers short delta into weekend illiquidity must buy back hedges if ETH holds above $3,120 into the US open, creating a slow short-cover bid into the $3,180-3,200 liquidity pocket where stops cluster. "
    "Invalidation: a 1-hour close below $3,085 kills the bid-absorption thesis — it is yesterday's low and the last higher-low; below it forced sellers take control."
)

def main():
    assert 1 <= len(TEXT) <= 600, f"length {len(TEXT)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
