with open("input.txt") as f:
    lines = f.read().splitlines()

graph = {}

for line in lines:
    line = line.strip()
    if line == "":
        continue
    parts = line.split("-")
    light = int(parts[0])
    neighbors = parts[1].split(",")

    if light not in graph:
        graph[light] = []

    for item in neighbors:
        other = int(item)
        if other not in graph:
            graph[other] = []
        if other not in graph[light]:
            graph[light].append(other)
        if light not in graph[other]:
            graph[other].append(light)

corners = []
for node in graph:
    if len(graph[node]) == 2:
        corners.append(node)

start = corners[0]
prev = None
curr = start
steps = 0

while True:
    nextnode = None
    for n in graph[curr]:
        if n != prev and len(graph[n]) <= 3:
            nextnode = n
            break
    if nextnode is None:
        break
    prev = curr
    curr = nextnode
    steps = steps + 1
    if len(graph[curr]) == 2:
        break

size = steps + 1

first = None
for n in graph[start]:
    if len(graph[n]) <= 3:
        first = n
        break

second = None
for n in graph[start]:
    if n != first:
        second = n
        break

coords = {}
coords[start] = (0, 0)
coords[first] = (0, 1)
coords[second] = (1, 0)

queue = [start, first, second]
dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while len(queue) > 0:
    u = queue.pop(0)
    r, c = coords[u]

    for v in graph[u]:
        if v in coords:
            continue
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= size or nc < 0 or nc >= size:
                continue

            taken = False
            for pos in coords.values():
                if pos == (nr, nc):
                    taken = True
                    break
            if taken:
                continue

            ok = True
            for w in graph[v]:
                if w in coords:
                    wr, wc = coords[w]
                    if abs(nr - wr) + abs(nc - wc) != 1:
                        ok = False
                        break
            if not ok:
                continue

            for node, pos in coords.items():
                pr, pc = pos
                if abs(nr - pr) + abs(nc - pc) == 1:
                    if node not in graph[v]:
                        ok = False
                        break
            if not ok:
                continue

            coords[v] = (nr, nc)
            queue.append(v)
            break

targets = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

# coord = a + gx * b + gy * c
def solve3(rows):
    m = [row[:] for row in rows]
    for col in range(3):
        piv = col
        for r in range(col + 1, 3):
            if abs(m[r][col]) > abs(m[piv][col]):
                piv = r
        m[col], m[piv] = m[piv], m[col]
        for r in range(col + 1, 3):
            factor = m[r][col] / m[col][col]
            for k in range(col, 4):
                m[r][k] = m[r][k] - factor * m[col][k]
    res = [0.0, 0.0, 0.0]
    for r in range(2, -1, -1):
        s = m[r][3]
        for k in range(r + 1, 3):
            s = s - m[r][k] * res[k]
        res[r] = s / m[r][r]
    return res

xrows = []
yrows = []
for lightid in [1, 2, 3]:
    gx, gy = coords[lightid]
    tx, ty = targets[lightid]
    xrows.append([1.0, float(gx), float(gy), float(tx)])
    yrows.append([1.0, float(gx), float(gy), float(ty)])

ax, bx, cx = solve3(xrows)
ay, by, cy = solve3(yrows)

targetgx, targetgy = coords[2026]
ansx = round(ax + targetgx * bx + targetgy * cx)
ansy = round(ay + targetgx * by + targetgy * cy)

print(str(ansx) + "," + str(ansy))