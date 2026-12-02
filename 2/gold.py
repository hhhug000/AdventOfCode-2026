with open("input.txt", "r") as file:
    program = file.read().strip()

colors = "roygbv"
counts = [0, 0, 0, 0, 0, 0]

for instruction in program:
    index = colors.index(instruction)
    counts[index] += 1

position = 0
distance = 0

for step in range(len(program)):
    for target in range(6, 0, -1):
        destination = (position + target) % 6
        if counts[destination] > 0:
            counts[destination] -= 1
            distance += target
            position = destination
            break

print(distance)