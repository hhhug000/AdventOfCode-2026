from fractions import Fraction

with open("input.txt", "r") as file:
    coords = file.read().strip().splitlines()

data = []

for line in coords:
    data.append(line.split(" "))

known = {}
eqsx = []
eqsy = []

for coord in data:
    if coord[2] == "at":
        pos = coord[3].split(",")
        known[coord[0]] = (int(pos[0]), int(pos[1]))
        eqsx.append(({coord[0]: Fraction(1)}, Fraction(int(pos[0]))))
        eqsy.append(({coord[0]: Fraction(1)}, Fraction(int(pos[1]))))
    elif coord[2] == "between":
        mid = coord[0]
        p1 = coord[3]
        p2 = coord[5]
        eqsx.append(({mid: Fraction(2), p1: Fraction(-1), p2: Fraction(-1)}, Fraction(0)))
        eqsy.append(({mid: Fraction(2), p1: Fraction(-1), p2: Fraction(-1)}, Fraction(0)))
    else:
        target = coord[0]
        base = coord[4]
        offset = coord[2].split(",")
        eqsx.append(({target: Fraction(1), base: Fraction(-1)}, Fraction(int(offset[0]))))
        eqsy.append(({target: Fraction(1), base: Fraction(-1)}, Fraction(int(offset[1]))))


def solveaxis(eqs):
    varslist = []
    for coeffs, rhs in eqs:
        for name in coeffs:
            if name not in varslist:
                varslist.append(name)

    rows = []
    for coeffs, rhs in eqs:
        row = []
        for name in varslist:
            row.append(coeffs.get(name, Fraction(0)))
        row.append(rhs)
        rows.append(row)

    n = len(varslist)
    pivotrow = 0
    pivots = {}

    for col in range(n):
        found = -1
        for r in range(pivotrow, len(rows)):
            if rows[r][col] != 0:
                found = r
                break
        if found == -1:
            continue

        temp = rows[pivotrow]
        rows[pivotrow] = rows[found]
        rows[found] = temp

        div = rows[pivotrow][col]
        for c in range(n + 1):
            rows[pivotrow][c] /= div

        for r in range(len(rows)):
            if r != pivotrow and rows[r][col] != 0:
                factor = rows[r][col]
                for c in range(n + 1):
                    rows[r][c] -= factor * rows[pivotrow][c]

        pivots[varslist[col]] = pivotrow
        pivotrow += 1

    solved = {}
    for name, r in pivots.items():
        onlyone = True
        for c in range(n):
            if varslist[c] != name and rows[r][c] != 0:
                onlyone = False
                break
        if onlyone:
            val = rows[r][n]
            if val.denominator == 1:
                solved[name] = int(val)
            else:
                solved[name] = float(val)
    return solved


xs = solveaxis(eqsx)
ys = solveaxis(eqsy)

for name in xs:
    if name in ys:
        known[name] = (xs[name], ys[name])


def getCoord(id):
    return known.get(id)

print(getCoord("X"))
