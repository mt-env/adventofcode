import sys

is_tree: list[list[bool]] = []

# again needs you to add a newline to the end of the input file
while (line := input()) != "":
    curr_line = []
    for char in line:
        if char == "#":
            curr_line.append(True)
        else:
            curr_line.append(False)
    is_tree.append(curr_line)

# for row in is_tree:
#     print(row)

def is_top_left_of_square(x: int, y: int, square_len: int) -> bool:
    # print(f"checking {x}, {y} with len {square_len}")
    if not is_tree[y][x]:
        return False
    if not is_tree[y][x + square_len]:
        return False
    if not is_tree[y + square_len][x]:
        return False
    if not is_tree[y + square_len][x + square_len]:
        return False
    return True

num_squares = 0
for y in range(len(is_tree) - 1):
    for x in range(len(is_tree[y]) - 1):
        for lens in range(1, min(len(is_tree[y]) - x, len(is_tree) - y)):
            if is_top_left_of_square(x, y, lens):
                # print(f"found square at {x}, {y} with len {lens}")
                num_squares += 1

print(num_squares)
