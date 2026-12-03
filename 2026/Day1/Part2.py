with open("input.txt") as bestand:
    regels = bestand.read().splitlines()
    result = 0
    numbers = {}
    highest = [
        {
            "number": 1000,
            "amount": 1000,
        },
        {
            "number": 1000,
            "amount": 1000,
        },
        {
            "number": 1000,
            "amount": 1000,
        },
    ]

    for regel in regels:
        if regel not in numbers:
            numbers[regel] = {
                "number": regel, 
                "amount": 1,
            }
        else: 
            numbers[regel]["amount"] += 1

    for x in range(0, 3):
        for number in numbers:
            if numbers[number]["amount"] < highest[x]["amount"]:
                highest[x] = {
                    "number": numbers[number]["number"],
                    "amount": numbers[number]["amount"],
                    "index": number
                }
        numbers.pop(highest[x]["index"])

print(int(highest[0]["number"]) * int(highest[1]["number"]) * int(highest[2]["number"]))