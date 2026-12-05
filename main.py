"""Bitcoin closing-price call for 7 December 2026 (make.fun bounty).

Writes one short prediction text to /output/entry.txt: exactly one exact
Bitcoin price in USD for the Binance BTC/USDT daily close on 7 December
2026, plus one sentence of concrete reasoning naming the levels and flow
behind that number.

Grounding (5 December 2026, ~23:50 UTC): BTC around $42,853 after a
capitulation cascade -- daily closes $58,935 (2 Dec), $52,853 (3 Dec),
$45,500 (4 Dec), intraday low $40,833 on 5 Dec, with the 14-day RSI at
12.6, the most oversold since November 2018. The call below is a dead-cat
bounce that holds the capitulation low but stalls just under the prior
close turned resistance, with US spot ETF outflows running.

Deterministic: no network, no clock, no randomness, stdlib only.
"""

import os
import re
import stat

TEXT = (
    "Bitcoin closes 7 December at $44,731. "
    "The $40,833 capitulation low holds as buyers defend $42,000, "
    "but the bounce stalls under the $45,500 prior close turned "
    "resistance amid a second straight day of US spot ETF outflows."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 240:
        raise ValueError("prediction text must be 1 to 240 characters")
    # Self-check: exactly one prediction price in USD in the call sentence,
    # and exactly one reasoning sentence after it.
    if len(re.findall(r"closes 7 December at \$[0-9,]+", TEXT)) != 1:
        raise ValueError("prediction must contain exactly one USD closing price")
    if len([s for s in TEXT.split(". ") if s.strip()]) != 2:
        raise ValueError("prediction must be one call sentence + one reasoning sentence")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
