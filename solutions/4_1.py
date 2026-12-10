instructions = ["r", "o", "y", "g", "b", "v"]


def check_len(code, n):
    cache = ["?"] * n
    for i in range(len(code)):
        if code[i] == "?":
            continue
        j = i % n
        if cache[j] != "?" and cache[j] != code[i]:
            return False
        cache[j] = code[i]
    return True


def min_instruction(code):
    for i in range(1, len(code) + 1):
        if check_len(code, i):
            return i
    raise ValueError("Unexpected")


codes = []
with open("./inputs/4.txt") as file:
    codes = file.read().splitlines()

total = 0
for code in codes:
    total += min_instruction(code)


print(total)
