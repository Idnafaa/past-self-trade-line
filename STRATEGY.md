# Strategy

## The line

> Hey past me — don't market-buy DOGE at $0.68 five minutes before Elon goes on SNL: he calls it a hustle, it dumps 40% on live TV, and your $500 is the punchline.

## The conceit

A warning slipped back in time to the exact five minutes when it could still
help: the peak of the Dogecoin mania, just before Elon Musk's Saturday Night
Live appearance on 8 May 2021 — the broadcast where he called DOGE "a hustle"
and the price dumped roughly 40% live on television.

## Why it fits the judge's criteria, in order

1. **Addressed to past self before a specific trade** — it opens "Hey past me"
   and targets one concrete buy: market-buying DOGE, minutes before a named
   event. Not generic advice.
2. **Sharpest / would have stopped the trade** — it doesn't say "be careful";
   it spoils the outcome in advance (the "hustle" line and the dump), removing
   the only reason to buy: the hope SNL would pump it.
3. **Funniest / most painfully true** — the closing turn, "your $500 is the
   punchline," is literally true: the loss was the joke, delivered on the show.
4. **Specific** — a named coin (DOGE), a price ($0.68, its peak), a moment
   (five minutes before SNL), a figure (40% dump), and an amount ($500).
5. **Everything in one line, no explanation** — a single sentence, no preamble
   or footnote.

## Technical note

`main.py` (Python 3.13, stdlib only, no network) writes the line plus a single
trailing newline to `/output/entry.txt`, creating `/output` if needed. The
line itself is 161 characters — inside the sealed gate of 1–280 UTF-8
characters, one line, not only whitespace. The program asserts the single-line
and length constraints before writing.
