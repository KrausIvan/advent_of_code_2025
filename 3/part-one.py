totalJoltage = 0


def getHighestJoltage(bank: str) -> None:
    global totalJoltage

    firstBattery = 0
    firstBatteryIndex = None
    secondBattery = 0

    for firstBatteryId in range(len(bank) - 1):
        if int(bank[firstBatteryId]) > firstBattery:
            firstBattery = int(bank[firstBatteryId])
            firstBatteryIndex = firstBatteryId

    for secondBatteryId in range(firstBatteryIndex + 1, len(bank)):
        if int(bank[secondBatteryId]) > secondBattery:
            secondBattery = int(bank[secondBatteryId])

    firstBattery, secondBattery = str(firstBattery), str(secondBattery)
    totalJoltage += int(firstBattery + secondBattery)

with open("input", "r") as input:
    for bank in input:
        bank = bank.strip()
        getHighestJoltage(bank)

print(totalJoltage)