from pathlib import Path


ENTRY = "I ate the last mince pie because Lucy asked me to scan Santa's bite marks and the prime suspect was buttering her toast."


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
