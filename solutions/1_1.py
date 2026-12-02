ids = []
with open("./inputs/1.txt") as file:
    ids = file.read().splitlines()

freqs = {}
for id in ids:
    if id not in freqs:
        freqs[id] = 0
    freqs[id] = freqs[id] + 1

freqs_sorted = sorted(freqs.items(), key=lambda x: x[1], reverse=True)
print(int(freqs_sorted[0][0]) * int(freqs_sorted[1][0]) * int(freqs_sorted[2][0]))
