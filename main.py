import os

# Final iteration, chosen by pairwise ranking of 20+ fresh candidates
# (first three ideas killed: evidence/blackmail, "I'm the cold one",
# plain stare-and-close) on surprise, originality, recognition, stakes
# and delivery. It stacks two twists in one 2 AM scene -- fridge light
# as suspect lighting (exposure stake) plus diet bargaining as
# "negotiating" with a roommate's cake (theft stake) -- and saves the
# punch word "cake" for last. It beat the runner-up ("At 2 AM you sniff
# expired milk, shrug, and put it back--I'm refrigeration, not
# absolution.") because that line, while original, never shows the open
# door in the dark; this one stages the exact brief scene and lands two
# jokes instead of one.
LINE = (
    "Stop standing in my open door at 2 AM, lit like a suspect, "
    "negotiating with your roommate's cake."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
