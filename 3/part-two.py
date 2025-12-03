totalJoltage = 0
digits = 12
startIndex = -1


def getHighestJoltage(bank: str) -> None:
    global totalJoltage
    global digits
    global startIndex
    startIndex = -1

    highestJoltageInBank = ""

    for digitLevel in range(1, digits + 1):
        highestActualDigit = 0

        avaibleLength = len(bank) - (startIndex + 1) - (digits - len(highestJoltageInBank) - 1)

        if avaibleLength == 0:
            highestJoltageInBank += bank[len(highestJoltageInBank): digits]
            break

        for digitIndex in range(startIndex + 1, startIndex + avaibleLength + 1):
            if int(bank[digitIndex]) > int(highestActualDigit) and digitIndex > startIndex:
                highestActualDigit = bank[digitIndex]
                startIndex = digitIndex

        highestJoltageInBank += str(highestActualDigit)

    totalJoltage += int(highestJoltageInBank)

with open("input", "r") as input:
    for bank in input:
        bank = bank.strip()
        getHighestJoltage(bank)

print(totalJoltage)