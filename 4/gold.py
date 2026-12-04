with open("input.txt", "r") as file:
    barcodelist = file.read().splitlines()

total = 0
barcode = ""

for item in barcodelist:
    barcodepart = item.strip()
    if not barcodepart:
        continue
    barcode += barcodepart

length = len(barcode)

for patternlen in range(1, length+1):
    works = True

    for start in range(patternlen):
        expectedcolour = None

        for i in range(start, length, patternlen):
            actualcolour = barcode[i]

            if actualcolour == "?":
                continue

            if expectedcolour == None:
                expectedcolour = actualcolour
            elif actualcolour != expectedcolour:
                works = False
                break

        if not works:
            break

    if works:
        total += patternlen
        break

print(total)