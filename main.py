# Liquidation Confession Sprint — make.fun bounty
# u-quiet-pika-28-9142-liquidation-confession-sprint-b22e619a
#
# The program writes one first-person confession of the entrant's worst
# crypto liquidation (1-120 characters) to /output/entry.txt.
#
# How the line was chosen (first draft):
# Twelve original candidates were hand-written against the judge's brief
# and scored 0-10 on the judge's own criteria, in the judge's order of
# weight:
#   1. confession — a funny one-line first-person crypto liquidation
#      confession, not a slogan, an observation, or someone else's loss
#   2. payoff — the joke lands on first read, surprise or turn inside
#      the sentence, no slow build
#   3. specificity — a real number, a token, a leverage level or a
#      timestamp anchors the loss to one moment the reader can see
#   4. ownership — unmistakably the loser speaking, owning the click
#      that cost them the money, not blaming the market
#   5. tightness — every word earns its place, fits in a breath,
#      nothing there to fill the cap
# Selection is deterministic: highest total wins, ties go to the shorter
# text. The output is byte-identical on every run.
#
# Scores below are confession / payoff / specificity / ownership /
# tightness, then the total.
#
# REVISION (second pass, after the first draft ran clean):
# The winning line's weak spot was slack before the punch: "went 50x long
# on ETH, and got liquidated" spends a whole clause ("went ... on") just
# getting to the verb, and "and got" then hands the liquidation to the
# market instead of keeping it on the entrant's own decision. Revised to
# "to go 50x long on ETH and got liquidated": the borrowing and the
# leverage are now one decision in one clause ("borrowed $8,000 to go"),
# one word cut, and the punch ("my fastest financial decision ever")
# lands on a decision the entrant fully owns. Tightness 9 -> 10,
# total 47 -> 48. Nothing else changed: the runners-up were re-read and
# none beats the revised line, because each of them pays for its twist
# with a passive verb ("watched", "got liquidated while I slept"), a
# missing number or token, or a turn that is only an observation while
# this one lands its twist on a specific, self-inflicted decision.

CANDIDATES = [
    # 9 / 9 / 10 / 10 / 10 = 48 (revised: "went 50x long on ETH, and got"
    # -> "to go 50x long on ETH and got", see note above)
    ("I borrowed $8,000 to go 50x long on ETH and got liquidated in "
     "11 minutes \u2014 my fastest financial decision ever.",
     48),
    # 9 / 9 / 10 / 10 / 9 = 47 (first draft of the winner, before revision)
    ("I borrowed $8,000, went 50x long on ETH, and got liquidated in "
     "11 minutes \u2014 my fastest financial decision ever.",
     47),
    # 9 / 9 / 9 / 9 / 8 = 44
    ("I longed BTC at $98,000 with 100x leverage because 'number go up,' "
     "and the market liquidated me in 40 seconds.",
     44),
    # 9 / 9 / 8 / 9 / 9 = 44
    ("I put my rent money on a 30x ETH long, got liquidated on a Sunday "
     "dip, and paid my landlord in apologies.",
     44),
    # 9 / 8 / 9 / 10 / 8 = 44
    ("I ignored the liquidation warning, added margin, and turned a "
     "$2,000 loss into a $9,000 obituary for my portfolio.",
     44),
    # 9 / 8 / 9 / 9 / 8 = 43
    ("I aped $1,000 into PEPE at 3 a.m., leveraged 25x, and woke up "
     "liquidated, broke, and still somehow bullish.",
     43),
    # 9 / 8 / 8 / 9 / 9 = 43 (trimmed to fit the cap; first draft ran 128)
    ("I set my stop-loss 'a little lower, just in case' and woke up to "
     "a $5,100 liquidation I still haven't opened.",
     43),
    # 9 / 8 / 8 / 9 / 8 = 42
    ("I sold my car, went 10x long on DOGE, and watched my liquidation "
     "price hit before the transfer even cleared.",
     42),
    # 9 / 8 / 8 / 9 / 8 = 42
    ("I turned $500 into $12,000 on BTC, then into $0 in one night by "
     "adding leverage at the top like a genius.",
     42),
    # 9 / 8 / 9 / 7 / 8 = 41
    ("My $3,200 long on SOL got liquidated at 4:17 a.m. while I slept, "
     "and my stop-loss was still 'thinking about it.'",
     41),
    # 9 / 8 / 8 / 8 / 8 = 41
    ("I watched my $6,400 account die in 90 seconds after I clicked 25x "
     "long on a coin I couldn't spell.",
     41),
    # 8 / 8 / 6 / 10 / 8 = 40
    ("I bought the top, leveraged the top, and got liquidated at the "
     "bottom \u2014 all in one Tuesday, all with my own two hands.",
     40),
    # Two more first drafts ran over the 120-character cap and were
    # dropped, not scored:
    #   "I set a 20x long on SOL at $212, went to make coffee, and came
    #   back to a liquidation email and a $4,300 lesson in gravity."
    #   (122 chars)
    #   "I set my stop-loss 'a little lower, just in case' and woke up
    #   to a $5,100 liquidation and a notification I still haven't
    #   opened." (128 chars; trimmed version scored above)
]

# The gate requires 1-120 characters of non-whitespace UTF-8 text.
GATE_MIN = 1
GATE_MAX = 120


def pick(candidates):
    best = None
    for text, score in candidates:
        assert GATE_MIN <= len(text) <= GATE_MAX, \
            f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The digest pins the exact bytes so a silent truncation or rewrite
    # cannot slip through unnoticed.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    expected = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert digest == expected, "entry.txt bytes differ from the chosen line"
    assert written == line, "entry.txt differs from the chosen line"
    assert GATE_MIN <= len(written.strip()) <= GATE_MAX, \
        "entry.txt outside the gate"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {digest} ({len(written)} chars)")


if __name__ == "__main__":
    main()
