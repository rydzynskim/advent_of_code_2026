import math


class Microwave:
    def __init__(self):
        self.val = "0"

    def reset(self):
        self.val = "0"

    def get_val(self):
        return int(self.val)

    def press(self, button):
        if len(button) == 3:
            self._append(button[1])
        elif button[1] == "*":
            self._mul(button[2])
        elif button[1] == "/":
            self._div(button[2])
        elif button[2] == "-" and button[3] == ">":
            self._replace(button[1], button[4])
        elif button == "[oct]":
            self._oct()
        elif button == "[bksp]":
            self._bksp()
        else:
            raise ValueError(f"invalid button {button}")

    def _append(self, num):
        if self.val == "0":
            self.val = num
        else:
            self.val += num

    def _mul(self, num):
        self.val = str(int(self.val) * int(num))

    def _div(self, num):
        self.val = str(int(self.val) // int(num))

    def _replace(self, a, b):
        tmp = ""
        for char in self.val:
            if char == a:
                tmp += b
            else:
                tmp += char
        self.val = tmp

    def _oct(self):
        num = int(self.val)
        if num == 0:
            return
        self.val = ""
        for i in range(math.floor(math.log(num, 8)), -1, -1):
            self.val += str(num // 8**i)
            num = num % 8**i

    def _bksp(self):
        if len(self.val) == 1:
            self.val = "0"
        else:
            self.val = self.val[: len(self.val) - 1]


buttons = []
with open("./inputs/5.txt") as file:
    buttons = file.read().split(" ")


unique = set()
microwave = Microwave()
for i in buttons:
    for j in buttons:
        for k in buttons:
            microwave.reset()
            microwave.press(i)
            unique.add(microwave.get_val())
            microwave.press(j)
            unique.add(microwave.get_val())
            microwave.press(k)
            unique.add(microwave.get_val())

total = 0
for num in unique:
    total += num

print(total)
