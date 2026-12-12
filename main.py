# Honest restart-popup entry: writes the entry text to /output/entry.txt.
import os

TEXT = "Restart required. Your 40 unsaved tabs and half-typed 'per my last email' will be preserved in spirit. Estimated downtime: 4 minutes. Actual: see you at lunch."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
