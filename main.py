import os
line = 'In 2030, our family group chat will have 14 members, 13 of them AI, and Mom stays only to approve the birthday messages they send each other.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
