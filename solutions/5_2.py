import math


def append(val, num):
    if val == "0":
        return num
    else:
        return val + num


def mul(val, num):
    return str(int(val) * int(num))


def div(val, num):
    return str(int(val) // int(num))


def replace(val, a, b):
    tmp = ""
    for char in val:
        if char == a:
            tmp += b
        else:
            tmp += char
    return tmp


def oct(val):
    num = int(val)
    if num == 0:
        return "0"
    ret = ""
    for i in range(math.floor(math.log(num, 8)), -1, -1):
        ret += str(num // 8**i)
        num = num % 8**i
    return ret


def bksp(val):
    if len(val) <= 1:
        return "0"
    else:
        return val[: len(val) - 1]


def press(val, button):
    if len(button) == 3:
        return append(val, button[1])
    elif button[1] == "*":
        return mul(val, button[2])
    elif button[1] == "/":
        return div(val, button[2])
    elif button[2] == "-" and button[3] == ">":
        return replace(val, button[1], button[4])
    elif button == "[oct]":
        return oct(val)
    elif button == "[bksp]":
        return bksp(val)
    else:
        raise ValueError(f"invalid button {button}")


def recurser(val, buttons, completed):
    if val in completed or len(val) > 4:
        return
    next_vals = []
    for button in buttons:
        next_vals.append(press(val, button))
    completed.add(val)
    for next_val in next_vals:
        recurser(next_val, buttons, completed)


buttons = []
with open("./inputs/5.txt") as file:
    buttons = file.read().split(" ")


current = set(["0"])
completed = set(["0"])
while len(current) > 0:
    next = set()
    for c in current:
        for button in buttons:
            n = press(c, button)
            if n not in completed and len(n) < 5:
                next.add(n)
        completed.add(c)
    current = next


total = 0
for num in completed:
    total += int(num)


print(total)
