with open("input.txt") as bestand:
    lines = bestand.read().splitlines()

lines = ["".join(lines)]
instructions = 0

for line in lines:
    line = list(line)
    for lengte in range(1, len(line) + 1):
        patroon = ["?"] * lengte
        past = True
        for i in range(len(line)):
            char = line[i]
            if char != "?":
                plek = i % lengte
                if patroon[plek] == "?":
                    patroon[plek] = char
                elif patroon[plek] != char:
                    past = False
                    break
        if past:
            instructions += lengte
            break

print(instructions)
