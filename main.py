import os

# Chosen by pairwise ranking of 30+ fridge-at-2-AM candidates against the
# judge's criteria (fridge voice, punchline, specificity, speed). It beat
# the runner-up ("...somehow I'm the cold one in this house") because it
# stacks three concrete exhibits under a blackmail stake and saves the
# punch ("six bites ago") for the final words.
LINE = (
    "I keep everything cold at 2 AM, including evidence: "
    "your roommate's cheesecake, sour milk put back, "
    "and 'just one bite' six bites ago."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
