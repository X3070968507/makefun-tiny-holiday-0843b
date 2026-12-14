import pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from main import ENTRY, CAP

def test_entry_within_cap():
    assert 1 <= len(ENTRY) <= CAP

def test_main_writes_entry():
    subprocess.run([sys.executable, "main.py"], check=True, cwd=pathlib.Path(__file__).parent)
    candidates = [pathlib.Path("/output/entry.txt"), pathlib.Path(__file__).parent / "output/entry.txt"]
    written = [p.read_text(encoding="utf-8") for p in candidates if p.exists()]
    assert ENTRY in written

if __name__ == "__main__":
    test_entry_within_cap(); test_main_writes_entry()
    print(f"PASS: {len(ENTRY)} chars within 1-{CAP}")
