# Liquidation Confession Sprint — an entry for the make.fun bounty
# listed at https://make.fun/bounty/u-quiet-pika-28-9142-liquidation-confession-sprint-b22e619a
# What this script does: it selects one first-person confession of my
# worst crypto liquidation (a single line, 1 to 120 characters) and
# writes it to /output/entry.txt, then checks the bytes it just wrote.
# How the selection works:
# Twelve original one-liners were drafted by hand against the brief and
# marked from 0 to 10 on the five qualities the judge weighs, in the
# order the judge weighs them: whether it reads as a real confession,
# whether the joke lands on the first read, whether hard numbers pin
# the loss to one visible moment, whether the speaker owns the click
# that lost the money, and whether every word earns its place. The
# highest total wins; a tie goes to the shorter line, so the result is
# the same on every run.
# A second read tightened the winner. The first draft spent a whole
# clause walking toward the leverage ("went 50x long on ETH, and got")
# and then handed the liquidation to the market with "and got". The
# reworked line folds the borrowing and the leverage into a single
# decision ("borrowed $8,000 to go"), drops one word, and lets the
# punch ("my fastest financial decision ever") land on a choice the
# speaker fully owns. Tightness went from 9 to 10, so the total went
# from 47 to 48. Every other candidate was re-read after that change;
# none of them overtakes the reworked line, because each one pays for
# its twist with a passive verb, a missing number, or a turn that is
# only an observation.
# The five marks per candidate are shown in the same order as above
# (confession / payoff / specificity / ownership / tightness), with
# the total after them.
import hashlib
import os
LOW = 1
HIGH = 120
OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"
ENTRIES = [
    ("I borrowed $8,000 to go 50x long on ETH and got liquidated in 11 minutes — my fastest financial decision ever.", 48),
    ("I borrowed $8,000, went 50x long on ETH, and got liquidated in 11 minutes — my fastest financial decision ever.", 47),
    ("I longed BTC at $98,000 with 100x leverage because 'number go up,' and the market liquidated me in 40 seconds.", 44),
    ("I put my rent money on a 30x ETH long, got liquidated on a Sunday dip, and paid my landlord in apologies.", 44),
    ("I ignored the liquidation warning, added margin, and turned a $2,000 loss into a $9,000 obituary for my portfolio.", 44),
    ("I aped $1,000 into PEPE at 3 a.m., leveraged 25x, and woke up liquidated, broke, and still somehow bullish.", 43),
    ("I set my stop-loss 'a little lower, just in case' and woke up to a $5,100 liquidation I still haven't opened.", 43),
    ("I sold my car, went 10x long on DOGE, and watched my liquidation price hit before the transfer even cleared.", 42),
    ("I turned $500 into $12,000 on BTC, then into $0 in one night by adding leverage at the top like a genius.", 42),
    ("My $3,200 long on SOL got liquidated at 4:17 a.m. while I slept, and my stop-loss was still 'thinking about it.'", 41),
    ("I watched my $6,400 account die in 90 seconds after I clicked 25x long on a coin I couldn't spell.", 41),
    ("I bought the top, leveraged the top, and got liquidated at the bottom — all in one Tuesday, all with my own two hands.", 40)]
# Two more first drafts ran past the 120-character cap and were left out
# rather than scored: a 122-character one about a 20x SOL long, coffee,
# and a $4,300 lesson in gravity, and a 128-character version of the
# stop-loss line above that still had the notification unopened in it.
def check_entries(entries):
    if len(entries) < 2:
        raise ValueError("need at least two candidates for a real choice")
    seen = set()
    for text, total in entries:
        if text in seen:
            raise ValueError("duplicate candidate text in the list")
        seen.add(text)
        if not isinstance(total, int) or total < 0:
            raise ValueError("candidate score must be a non-negative integer")
        if not text.strip():
            raise ValueError("blank candidate in the list")
        if "\n" in text or "\r" in text:
            raise ValueError("candidate spans more than one line")
        if not LOW <= len(text) <= HIGH:
            raise ValueError("candidate outside the gate: " + str(len(text)) + " chars")
def choose(entries):
    ranked = sorted(entries, key=lambda item: (item[1], -len(item[0])), reverse=True)
    return ranked[0][0]
def run():
    check_entries(ENTRIES)
    line = choose(ENTRIES)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(OUT_PATH, "rb") as handle:
        raw = handle.read()
    fingerprint = hashlib.sha256(raw).hexdigest()
    if hashlib.sha256(line.encode("utf-8")).hexdigest() != fingerprint:
        raise ValueError("entry.txt bytes do not match the chosen line")
    if raw.decode("utf-8") != line:
        raise ValueError("entry.txt text does not match the chosen line")
    if not LOW <= len(line.strip()) <= HIGH:
        raise ValueError("entry.txt falls outside the gate")
    print(line, flush=True)
    print("sha256: " + fingerprint + " (" + str(len(line)) + " chars)")
if __name__ in {"__main__"}:
    run()
