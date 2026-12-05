import os

TEXT = (
    "ETH closes tomorrow lower, near $1,180, and any bounce dies below $1,412. "
    "Dec 4's $3.76B liquidation cascade cleared leveraged longs, but the seller who "
    "remains is structural: spot ETH ETFs bled $155M on Dec 3 with zero inflow days "
    "in December, and that bid does not return until Monday's US open. On Sunday's "
    "thin books, tests of today's $1,243 low meet stops, not bids, so each break "
    "extends. Wrong on a 4-hour Coinbase close above $1,412, Friday's close - "
    "reclaiming the breakdown level means buyers absorbed the supply this call "
    "says is still there."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
