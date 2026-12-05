forest = []
with open("./inputs/3.txt") as file:
    forest = file.read().splitlines()


n = len(forest)
squares = 0
for row in range(n):
    for col in range(n):
        if forest[row][col] == ".":
            continue
        for size in range(1, n):
            right_col = col + size
            bottom_row = row + size
            if 0 > bottom_row or bottom_row >= n or 0 > right_col or right_col >= n:
                break
            if (
                forest[row][right_col] == "#"
                and forest[bottom_row][col] == "#"
                and forest[bottom_row][right_col] == "#"
            ):
                squares += 1

print(squares)
