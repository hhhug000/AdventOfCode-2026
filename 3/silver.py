with open("input.txt", "r") as f:
    file = f.read()

forest = file.strip().splitlines()

h = len(forest)
w = len(forest[0])
squares = 0 

for i in range(h):
    for j in range(w):
        if forest[i][j] != "#":
            continue
        sidelen = 1
        while i + sidelen < h and j + sidelen < w:
            if forest[i][j + sidelen] == "#" and forest[i + sidelen][j] == "#" and forest[i + sidelen][j + sidelen] == "#":
                squares += 1
            sidelen += 1

print(squares)