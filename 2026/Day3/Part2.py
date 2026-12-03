with open("input.txt") as file:
    lines = file.read().splitlines()

trees = []
count = 0

for y in range(len(lines)):
    lines[y] = list(lines[y])
    for x in range(len(lines[y])):
        if lines[y][x] == "#":
            trees.append((x, y))


for ax, ay in trees:
    for bx, by in trees:
        if (ax, ay) != (bx, by):
            dx = bx - ax
            dy = by - ay

            c = (bx - dy, by + dx)
            d = (ax - dy, ay + dx)

            if c in trees and d in trees:
                count += 1

print(count // 4) 

        