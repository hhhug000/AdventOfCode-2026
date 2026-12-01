from collections import Counter

with open("input.txt", "r") as f:
    data = f.readlines()

cleandata = []
for line in data:
    cleandata.append(int(line.strip()))

topnums = Counter(cleandata).most_common()[-3:]

total = 1

for id in topnums:
    total *= id[0]

print(total)