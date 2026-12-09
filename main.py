from pathlib import Path

LINE = "I hit Report Phishing on the 9:00 deadline reminder, and IT quarantined it until noon."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
