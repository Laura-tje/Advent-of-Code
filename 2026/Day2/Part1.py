with open("input.txt") as file:
    bestand = file.read()

input = list(bestand)
colors = {
    "r": 1, 
    "o": 2, 
    "y": 3, 
    "g": 4, 
    "b": 5, 
    "v": 6,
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
   

    