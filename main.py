"""Entry for make.fun bounty: Name a Tiny Holiday for Today (u-jefflie-name-a-tiny-holiday-for-today-78da6df6)"""
import pathlib

ENTRY = "Second-Chance Sock Day: wear mismatched socks proudly, rescue one lonely sock from the drawer, and let it be today's tiny hero."
CAP = 140

def main():
    assert 1 <= len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars outside gate 1-{CAP}"
    try:
        out = pathlib.Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = pathlib.Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words (gate 1-{CAP}) -> {out}")

if __name__ == "__main__":
    main()
