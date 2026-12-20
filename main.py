"""What the Fridge Grumbles at 2 AM - one-line entry.

Method (from the comedy notes): kill the first three obvious ideas
(staring/diet, door left open, leftovers turning into science), then
write 10+ candidates and rank them pairwise on the judge's criteria:
fridge voice at 2 AM, a real punchline in one pass, cold and put-upon
specificity (what it keeps / overhears), freshness over stock snack
lines, and economy with the punch landing last.
"""

import os

# Killed first: stock angles every entrant reaches for.
KILLED = [
    "It's 2 AM, stop staring at me like the diet will change its mind.",
    "You left my door open again; I am cooling the whole kitchen now.",
    "Your leftovers have become a science project and I want no credit.",
]

CANDIDATES = [
    # (line, voice, punch, specificity, freshness, economy) each 1-5
    ("It's 2 AM. You open me, stare, close me, then blame me when the cheese you never bought isn't there.", 5, 4, 4, 3, 3),
    ("At 2 AM you judge the pickles, eat the cake standing up, and call it my influence in the morning.", 4, 4, 4, 4, 4),
    ("I keep your secrets cold: three condiments, no food, and a birthday cake slice from someone else's breakup.", 5, 4, 5, 4, 4),
    ("You trust me with insulin, leftovers, and that unlabeled jar since 2023, but suddenly my humming is the problem?", 5, 4, 5, 4, 3),
    ("2 AM again: you came for water, left with whipped cream straight from the can, and I get called the enabler.", 5, 4, 4, 4, 4),
    ("I preserved your wedding cake for a year; you couldn't preserve one New Year's resolution past the cheese drawer.", 5, 4, 5, 3, 4),
    ("Stop asking the light if there's food. It has seen the same three pickles and a lemon half you keep pretending is a plan.", 4, 5, 5, 4, 3),
    ("At 2 AM, I'm not a fridge, I'm a confessional with a light: you eat the frosting, I keep the evidence cold.", 5, 4, 4, 4, 4),
    ("You opened me four times hoping groceries appeared; the only thing maturing in here is that unlabeled soup.", 5, 5, 4, 4, 4),
    ("I chilled champagne for your promotion and leftovers through your breakup; at 2 AM, just admit tonight is about the ham.", 5, 5, 5, 4, 4),
    ("2 AM: you whisper 'just looking' to a jar of olives, then eat six like they owed you money.", 4, 5, 4, 4, 5),
    # Winner after pairwise pass: crisper spinach is a specific grudge
    # nobody stock-writes, "hopeful / soup" is the turn, and the last
    # word "dark" lands the 2 AM fridge voice in one pass.
    ("Your spinach enters my crisper hopeful and leaves as soup, yet at 2 AM you open me like groceries grow in the dark.", 5, 5, 5, 5, 5),
    ("The condiments have lived here rent-free since 2021; at 2 AM, I am not evicting the mustard for your midnight cheese.", 5, 4, 5, 4, 3),
    ("I've kept your breakup cake, emergency butter, and one jar unlabeled since 2023. Ask the pickles what's for dinner.", 5, 4, 5, 4, 4),
]

MAX_CHARS = 139


def pick_winner(candidates):
    """Pairwise-style ranking: total judge score, shorter line wins ties."""
    valid = [c for c in candidates if 1 <= len(c[0]) <= MAX_CHARS]
    return max(valid, key=lambda c: (sum(c[1:]), -len(c[0])))[0]


def main():
    line = pick_winner(CANDIDATES)
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        # Local runs without a writable /output fall back beside the script.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line)
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
