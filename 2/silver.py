with open("input.txt", "r") as f:
    data = f.read().strip()

colors = "roygbv"
i = 0
distance = 0

for instruction in data:
    target = colors.index(instruction)
    dist = (target - i) % 6
    if dist == 0:
        dist = 6
    distance += dist
    i = target

print(distance)