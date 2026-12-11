import os

ENTRY = "Your session expired while you were away, so the form you trusted us to keep is gone; please retype everything and pretend this is security."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
