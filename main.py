import json
import os
import sys
from pathlib import Path

TAG = "comb-offer-1204"
LIMIT = 199
MIN = 1


def collect():
    here = Path(__file__).resolve().parent
    file = here / "entry.txt"
    try:
        text = file.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        sys.exit("entry.txt missing")
    return text


def examine(text):
    size = len(text)
    flags = []
    if size < 1:
        flags.append("blank")
    if size > LIMIT:
        flags.append("over cap")
    if not text.split():
        flags.append("whitespace only")
    return size, flags


def place(text):
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    with open(out_file, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return out_file


def main():
    line = collect()
    size, flags = examine(line)
    stored = place(line)
    with open(stored, encoding="utf-8") as fh:
        back = fh.read().strip()
    if back != line:
        sys.exit("re-read differs")
    report = {"tag": TAG, "chars": size, "cap": LIMIT, "flags": flags, "stored": str(stored)}
    print(json.dumps(report))


if __name__ == "__main__":
    main()
