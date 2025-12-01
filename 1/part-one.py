dial: int = 50 # 0 - 99
zeroStates = 0 # L or R

def applySequence(direction: str, rotation: int) -> None:
    global dial
    global zeroStates

    if direction == "L":
        dial = (dial - rotation) % 100
    elif direction == "R":
        dial = (dial + rotation) % 100
    if dial == 0:
        zeroStates += 1


with open("input", "r") as input:
    for sequence in input:
        sequence = sequence.strip()
        direction, rotation = sequence[0], int(sequence[1::])
        applySequence(direction, rotation)

print(zeroStates)