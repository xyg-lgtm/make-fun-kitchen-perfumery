import sys
from pathlib import Path

print("Golden Hour")
print("Inspired by J’adore · 10 ml roller")
entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
print(entry, end="")

output = Path("/output/entry.txt")
try:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
except OSError as exc:
    print(f"Warning: could not write {output}: {exc}", file=sys.stderr)
