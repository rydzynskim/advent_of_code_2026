def valid(p, n):
    return 0 <= p[0] < n and 0 <= p[1] < n


def rotate(row, col, row_shift, col_shift):
    first = [row, col]
    second = [row + row_shift, col + col_shift]
    third = [second[0] + col_shift, second[1] - row_shift]
    fourth = [third[0] - row_shift, third[1] - col_shift]
    return [first, second, third, fourth]


forest = []
with open("./inputs/3.txt") as file:
    forest = file.read().splitlines()


n = len(forest)
squares = 0
for row in range(n):
    for col in range(n):
        if forest[row][col] == ".":
            continue
        for row_shift in range(1, n):
            for col_shift in range(n):
                first, second, third, fourth = rotate(row, col, row_shift, col_shift)
                if (
                    not valid(first, n)
                    or not valid(second, n)
                    or not valid(third, n)
                    or not valid(fourth, n)
                ):
                    continue
                if (
                    forest[first[0]][first[1]] == "#"
                    and forest[second[0]][second[1]] == "#"
                    and forest[third[0]][third[1]] == "#"
                    and forest[fourth[0]][fourth[1]] == "#"
                ):
                    squares += 1


print(squares)
