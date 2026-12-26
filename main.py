from pathlib import Path


ENTRY = "I ate the last mince pie to get one Christmas photo with everyone's eyes open, and Dad hasn't blinked in 32 gigabytes."


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
