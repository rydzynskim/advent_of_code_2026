waypoints = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def dist(current, next):
    d = waypoints[next] - waypoints[current]
    if d <= 0:
        d += 6
    return d


def get_furthest(current, possible):
    dists = []
    for p in possible:
        dists.append((p, dist(current, p)))
    dists_sorted = sorted(dists, key=lambda x: x[1], reverse=True)
    return dists_sorted[0][0]


program = ""
with open("./inputs/2.txt") as file:
    program = file.read()

rearranged = []
current = "r"
possible = set(list(program))
while len(rearranged) < len(program):
    next = get_furthest(current, possible)
    for instruction in program:
        if instruction == next:
            rearranged.append(instruction)
    possible.remove(next)
    current = next


total = 0
current = "r"
for instruction in rearranged:
    total += dist(current, instruction)
    current = instruction

print(total)
