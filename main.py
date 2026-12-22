# Phone at 3% — one-line comedy entry.
# Writes a single sentence (<=140 chars) to /output/entry.txt.
import os

# The joke: a dying phone wasting its final charge on the accidental
# ceiling photo every group chat eventually receives.
LINE = (
    "At 3%, I'm spending my last strength opening the camera "
    "to photograph the ceiling — my final message to the group chat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
