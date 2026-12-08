with open("input.txt", "r") as f:
    raw = f.read()

lines = []
for line in raw.splitlines():
    cleaned = line.strip()
    if cleaned:
        lines.append(cleaned)

seed = lines[0].split(":", 1)[1].strip()
start = int(lines[1].split(":", 1)[1].strip())
length = int(lines[2].split(":", 1)[1].strip())

chars = list(seed)
need = start + length - 1
step = 1

while len(chars) < need:
    part = chars[step - 1 : step - 1 + step]
    part.reverse()
    chars.extend(part)
    step += 1

password = "".join(chars[start - 1 : start - 1 + length])
print(password)