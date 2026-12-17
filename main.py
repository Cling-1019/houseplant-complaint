import os

LINE = "Hi, it's the fern. Seven days, no water. The cactus is thriving out of spite; the rest of us are drafting a will."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
