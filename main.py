import os

LINE = "SOL 24h low: $52.40. Dec 5's -18.9% flush never retested $53.21, and fear at 12 leaves the $53.33 year low to break."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
