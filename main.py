"""Daily Solana Research Formula.

Prints the entry to stdout and writes it to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Daily 07:00 UTC: (1) Fetch Birdeye OHLCV + DexScreener trending + "
    "Helius token transfers. (2) Filter: liquidity \u2265$100k, 24h volume "
    "\u2265$500k, top-10 holders <40%. (3) glm-5.3-flash scores 0\u201310 on "
    "momentum, holder growth, rug risk; keep \u22657. (4) Telegram alert "
    "with entry, invalidation, size; dedup by token+signal hash, 6h "
    "cooldown. (5) Nightly: log PnL to SQLite, prune stale tokens. "
    "Failures: exponential backoff, skip bad rows, alert on 3 straight "
    "failures. Cost <$1/day via cached calls."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, "entry must be 1-600 characters"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
