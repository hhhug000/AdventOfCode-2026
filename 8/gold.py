import math

with open("input.txt", "r") as f:
    raw = f.read()

lines = []
for line in raw.splitlines():
    cleaned = line.strip()
    if cleaned:
        lines.append(cleaned)

seed = lines[0].split(":", 1)[1].strip()
start = int(lines[1].split(":", 1)[1].strip()) + 100000000000000
length = int(lines[2].split(":", 1)[1].strip())

base = len(seed)
result = []

for pos in range(start, start + length):
    cur = pos
    while cur > base:
        dist = cur - base
        step = (math.isqrt(8 * dist - 7) + 1) // 2
        prev = (step - 1) * step // 2
        offset = dist - prev - 1
        cur = 2 * step - 1 - offset
    result.append(seed[cur - 1])

password = "".join(result)
print(password)