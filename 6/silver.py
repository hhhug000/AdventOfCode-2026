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
mid = size // 2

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

while len(queue) > 0:
    u = queue.pop(0)
    r, c = coords[u]
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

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

for node, pos in coords.items():
    if pos == (mid, mid):
        print(node)