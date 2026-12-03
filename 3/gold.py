with open("input.txt", "r") as f:
    file = f.read()

forest = file.strip().splitlines()

h = len(forest)
w = len(forest[0])
squares = set()

# create list of tree coords so i can just loop through each unique pair later on
trees = []
for i in range(h):
    for j in range(w):
        if forest[i][j] == "#":
            trees.append((i, j))

treeset = set(trees)

for row in range(len(trees)):
    startrow, startcol = trees[row]
    for col in range(row + 1, len(trees)):
        endrow, endcol = trees[col]
        rowdiff = endrow - startrow
        coldiff = endcol - startcol

        nextrow, nextcol = startrow - coldiff, startcol + rowdiff
        otherrow, othercol = endrow - coldiff, endcol + rowdiff

        if (nextrow, nextcol) in treeset and (otherrow, othercol) in treeset:
            corners = tuple(sorted(((startrow, startcol), (endrow, endcol), (nextrow, nextcol), (otherrow, othercol))))
            squares.add(corners)

print(len(squares))