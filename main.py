import os

LINE = "SOL lowest next 24h: $52.40 — Dec 5's -18.9% flush never retested its $53.21 week low, and fear at 12 leaves that $53.33 year low to break."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
