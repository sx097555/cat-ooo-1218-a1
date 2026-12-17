import os

LINE = "OOO: My human is on vacation. I've claimed the warm chair, ignored your email, and will respond only to tuna, a sunbeam, or a door left suspiciously closed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
