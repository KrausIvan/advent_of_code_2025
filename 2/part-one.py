addedNumbers = 0

input = open("input")
ids = input.read().split(",")

for item in ids:
    idPair = item.split("-")
    start = int(idPair[0])
    end = int(idPair[-1])
    for id in range(start, end + 1):
        firstHalf = str(id)[:len(str(id)) // 2]
        secondHalf = str(id)[len(str(id)) // 2:]
        if firstHalf == secondHalf:
            addedNumbers += id
print(addedNumbers)