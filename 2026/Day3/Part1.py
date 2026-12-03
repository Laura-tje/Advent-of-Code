with open("input.txt") as file:
    lines = file.read().splitlines()

trees = []
count = 0


for y in range(len(lines)):
    lines[y] = list(lines[y])
    for x in range(len(lines[y])):
        if lines[y][x] == "#":
            trees.append(x)

    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            left = trees[i]
            right = trees[j]
            space = right - left 
            down = y + space  

            if down < len(lines):
                if lines[down][left] == "#" and lines[down][right] == "#":
                    count += 1  
    trees = []

print(count)
        