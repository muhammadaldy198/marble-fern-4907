import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = "I hit Report Phishing on the 9:00 deadline reminder, and IT quarantined it until noon."
INCUMBENT = 'I told my boss I\'d finish today, and "today" has been under review for three days.'


def run():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    r = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    return out.read_bytes(), out.read_text(encoding="utf-8")


def test_gate_and_determinism():
    raw1, t1 = run()
    raw2, t2 = run()
    assert raw1 == raw2 == FINAL.encode("utf-8") == t1.encode("utf-8")
    assert 1 <= len(t1) <= 140 and t1.strip() and "\n" not in t1 and "\r" not in t1
    assert t1 == t1.strip()
    assert t1 != INCUMBENT
    assert t1.endswith("noon.")
    assert t1.count(".") == 1  # single sentence


if __name__ == "__main__":
    test_gate_and_determinism()
    print("PASS len=", len(FINAL))
