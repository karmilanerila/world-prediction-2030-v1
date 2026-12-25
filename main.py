part1 = 'In 2030, our family group chat will have 14 members, 13 of them AI, '
part2 = 'and Mom stays only to approve the birthday messages they send each other.'
import os
line = part1 + part2
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
