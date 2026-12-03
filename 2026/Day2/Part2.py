with open("input.txt") as file:
    bestand = file.read()

input = list(bestand)

colors = {
    "r": 1, 
    "o": 6, 
    "y": 5, 
    "g": 4, 
    "b": 3, 
    "v": 2,
    }

Path = [
    "r",
    "o",
    "y",
    "g",
    "b",
    "v"
]

lastColor = "r"
index = 0
input.sort(key=colors.get)

def get_steps(digit):
    global lastColor
    global index
    newColor = 0
    amountSteps = 0

    for color in Path:
        if color == str(lastColor):
            index = Path.index(color)
        if color == digit:
            newColor = Path.index(color)

    if amountSteps == 0:
        if newColor - index  > 0:
            amountSteps = newColor - index
        else: 
            amountSteps = 6 - (index - newColor)    

    lastColor = digit
    return amountSteps

steps = 0

for i in input:
    steps += get_steps(i)
    
print(steps)
   

    