with open("input.txt", "r") as file:
    coords = file.read().strip().splitlines()

data = []

for line in coords:
    data.append(line.split(" "))

def getCoord(id):
    for coord in data:
        if coord[0] == id:
            if coord[2] == "at":
                pos = coord[3].split(",")
                return (int(pos[0]), int(pos[1]))
            elif coord[2] == "between":
                other1x, other1y = getCoord(coord[3])
                other2x, other2y = getCoord(coord[5])
                newx = ( other1x + other2x ) / 2
                newy = ( other1y + other2y ) / 2
                return(newx, newy)
            else:
                offset = coord[2].split(",")
                otherx, othery = getCoord(coord[4])
                return (otherx + int(offset[0]), othery + int(offset[1]))

print(getCoord("SHOVEL"))