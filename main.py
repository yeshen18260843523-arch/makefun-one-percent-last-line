"""A phone spending its final percent of battery on one honest sentence."""

FINAL_BREATH = (
    "1% left, so briefly: I saved your photos, ignored your ex, "
    "and now I need a charger more than you need closure."
)


def check_battery_budget(line):
    if "\n" in line or "\r" in line:
        raise ValueError("last words must fit on one line")
    if not 0 < len(line) < 160:
        raise ValueError(f"last words run {len(line)} chars; limit is under 160")
    if line != line.strip():
        raise ValueError("no battery to waste on stray spaces")
    return line


def whisper(line):
    line = check_battery_budget(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(line + "\n")
    except OSError:
        print(line)


if __name__ == "__main__":
    whisper(FINAL_BREATH)
