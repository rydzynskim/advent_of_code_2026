program = ""
with open("./inputs/2.txt") as file:
    program = file.read()

waypoints = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

total = 0
current = "r"
for instruction in program:
    step = waypoints[instruction] - waypoints[current]
    if step <= 0:
        step += 6
    total += step
    current = instruction

print(total)
