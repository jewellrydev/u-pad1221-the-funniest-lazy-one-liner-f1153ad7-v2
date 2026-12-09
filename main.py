"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single lazy one-liner to /output/entry.txt.
"""

ENTRY = "I was too lazy to take the bins out for 9 days, so the raccoons moved in \u2014 and now my neighbour Mrs. Hart pays me $40 a week in protection money to keep them out of her garden."

assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY, "ENTRY must be a single line"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
