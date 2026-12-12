"""Writes one loading screen tip about surviving everyday adult life."""
import os

TIP = "Tip: autosaving your laundry. There is no manual save, and the dryer only loads during meetings."

tip = TIP.strip()
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(tip)
