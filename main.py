import os

line = ("Your prompt said 'make it better' — "
        "that's not a brief, "
        "that's you outsourcing the thinking "
        "and blaming me for guessing wrong.")

# Keep the line within 140 characters.
assert len(line) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
