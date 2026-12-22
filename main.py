from pathlib import Path

print("Golden Hour")
print("Inspired by J’adore · 10 ml roller")
print(Path(__file__).with_name("entry.txt").read_text(encoding="utf-8"), end="")
