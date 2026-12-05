with open("input.txt", "r") as file:
    rawbuttons = file.read()

tokens = []
start = -1
for index, char in enumerate(rawbuttons):
    if char == "[":
        start = index
    elif char == "]" and start != -1:
        tokens.append(rawbuttons[start : index + 1])
        start = -1

buttons = []
for raw in tokens:
    label = raw.strip("[]")
    if label == "oct":
        buttons.append(("oct", None, None))
    elif label == "bksp":
        buttons.append(("bksp", None, None))
    elif label.startswith("*"):
        buttons.append(("mul", int(label[1:]), None))
    elif label.startswith("/"):
        buttons.append(("div", int(label[1:]), None))
    elif "->" in label:
        leftside, rightside = label.split("->")
        buttons.append(("rep", leftside, rightside))
    else:
        buttons.append(("app", label, None))

reachable = {0}
prevresults = {0}

while prevresults:
    newresults = set()
    for num in prevresults:
        for kind, firstarg, secondarg in buttons:
            if kind == "oct":
                candidate = int(oct(num)[2:])
            elif kind == "bksp":
                candidate = num // 10
            elif kind == "mul":
                candidate = num * firstarg
            elif kind == "div":
                candidate = num // firstarg
            elif kind == "rep":
                candidate = int(str(num).replace(firstarg, secondarg))
            else:
                if num == 0:
                    candidate = int(firstarg)
                else:
                    candidate = int(str(num) + firstarg)

            if len(str(candidate)) > 4:
                result = num
            else:
                result = candidate

            if result not in reachable:
                reachable.add(result)
                newresults.add(result)
    prevresults = newresults

total = 0
for i in reachable:
    total += i

print(total)