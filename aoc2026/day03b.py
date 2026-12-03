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

def square_if_exists(x: int, y: int, dy: int, dx) -> set[tuple[int, int]] | None:
    if dy == 0 and dx == 0:
        return None
    corner1 = (x, y)
    corner2 = (corner1[0] + dx, corner1[1] + dy)
    corner3 = (x - dy, y + dx)
    corner4 = (corner3[0] + dx, corner3[1] + dy)
    corners: set[tuple[int, int]] = set([corner1, corner2, corner3, corner4])
    for corner in corners:
        if not is_tree2(*corner):
            return None
    return corners


def in_bounds(x: int, y: int) -> bool:
    return 0 <= y < len(is_tree) and 0 <= x < len(is_tree[y])

def is_tree2(x: int, y: int) -> bool:
    if not in_bounds(x, y):
        return False
    return is_tree[y][x]

corners_found: set[frozenset[tuple[int, int]]] = set()
for y in range(len(is_tree)):
    for x in range(len(is_tree[y])):
        if not is_tree2(x, y):
            continue
        for dy in range(len(is_tree)):
            for dx in range(len(is_tree)):
                # print(f"running for {x}, {y} with dx {dx} and dy {dy}")
                if (sq := square_if_exists(x, y, dx, dy)) is None:
                    continue
                corners_found.add(frozenset(sq))

print(len(corners_found))
