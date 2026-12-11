import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than humans "
    "\u2014 not because they think better, but because they never tire of the "
    "dull, fiddly work humans hurry past."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(SENTENCE)} characters to /output/entry.txt")
