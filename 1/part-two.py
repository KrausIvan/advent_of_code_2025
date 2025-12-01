dial: int = 50  # 0 - 99
zeroStates = 0  # L or R

def applySequence(direction: str, rotation: int) -> None:
    global dial, zeroStates

    if direction == "R":
        new = dial + rotation
        if dial != 0:
            zeroStates += new // 100
        else:
            zeroStates += rotation // 100
        dial = new % 100

    elif direction == "L":
        new = dial - rotation
        if rotation >= dial != 0:
            zeroStates += 1 + (rotation - dial) // 100
        else:
            zeroStates += rotation // 100
        dial = new % 100

with open("input", "r") as input:
    for sequence in input:
        sequence = sequence.strip()
        direction, rotation = sequence[0], int(sequence[1::])
        applySequence(direction, rotation)

print(zeroStates)

#
# applySequence("L", 68)
# print(dial)
# print(zeroStates)
# print("")
#
#
# applySequence("L", 30)
# print(dial)
# print(zeroStates)
# print("")
#
#
# applySequence("R", 48)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("L", 5)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("R", 60)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("L", 55)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("L", 1)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("L", 99)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("R", 14)
# print(dial)
# print(zeroStates)
# print("")
#
# applySequence("L", 82)
# print(dial)
# print(zeroStates)
# print("")