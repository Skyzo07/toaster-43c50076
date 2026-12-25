import os

# The excuse is assembled from its grudge and its punchline so the
# back half lands as one beat when the judge reads /output/entry.txt.
GRUDGE = "You have not emptied my crumb tray since March"
PUNCHLINE = "so yes, your toast now comes pre-smoked by its ancestors."


def excuse() -> str:
    line = f"{GRUDGE}, {PUNCHLINE}"
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(excuse())


if __name__ == "__main__":
    main()
