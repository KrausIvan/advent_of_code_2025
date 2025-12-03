addedNumbers = 0

input = open("input")
ids = input.read().split(",")
#ids = ["11-22"]

for item in ids:
    idPair = item.split("-")
    start = int(idPair[0])
    end = int(idPair[-1])
    for id in range(start, end + 1):
        strId = str(id)
        for patternRange in range(1, len(strId)):
            pattern = strId[:patternRange]
            nTimes = len(strId) // (patternRange)
            #print(f"{nTimes} krát string {pattern} je {pattern * nTimes}\n")
            if (nTimes * pattern) == strId:
                #print(f"{strId} toto se opakuje {patternRange}×")
                addedNumbers += id
                break
print(addedNumbers)