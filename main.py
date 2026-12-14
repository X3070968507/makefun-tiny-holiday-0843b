"""Entry for make.fun bounty: Name a Tiny Holiday for Today (u-jefflie-name-a-tiny-holiday-for-today-78da6df6)"""
import pathlib

ENTRY = "Second-Chance Sock Day: wear mismatched socks, rescue the loneliest one from your drawer, and give it a proud parade around the room."
CAP = 140

def validate(entry: str) -> str:
    """Return the trimmed entry, enforcing the 1-140 character gate."""
    entry = entry.strip()
    assert 1 <= len(entry) <= CAP, f"entry {len(entry)} chars outside gate 1-{CAP}"
    assert ":" in entry, "entry must name the holiday, then say how to celebrate it"
    return entry

def main():
    entry = validate(ENTRY)
    try:
        out = pathlib.Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(entry, encoding="utf-8")
    except OSError:
        out = pathlib.Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(entry, encoding="utf-8")
    print(entry)
    print(f"{len(entry)} chars, {len(entry.split())} words (gate 1-{CAP}) -> {out}")

if __name__ == "__main__":
    main()
