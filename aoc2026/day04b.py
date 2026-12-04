from math import ceil


def solve_barcode(barcode: str) -> int:
    positions: list[tuple[str, int]] = []
    for (pos, ch) in enumerate(barcode):
        if ch == "?":
            continue
        positions.append((ch, pos))

    for n in range(1, len(barcode)):
        if (pattern := try_make_pattern(positions, n)) is None:
            continue
        # if not check(pattern, barcode):
        #     print("barcode pattern logic broken")
        #     exit(1)
        # print(pattern)
        return n
    return len(barcode)

def try_make_pattern(positions: list[tuple[str, int]], n: int) -> str | None:
    pattern: list[str] = ["?"] * n
    for (ch, pos) in positions:
        if pattern[pos % n] == ch:
            continue
        if pattern[pos % n] == "?":
            pattern[pos % n] = ch
        else:
            return None
    return "".join(pattern)


# def check(pattern: str, barcode: str) -> bool:
#     repeats = ceil(len(barcode) / len(pattern))
#     generated = (pattern * repeats)[:len(barcode)]
#     for i in range(len(generated)):
#         actual = generated[i]
#         expected = barcode[i]
#         if expected == "?":
#             continue
#         if actual != expected:
#             return False
#     return True

big_barcode: list[str] = []

# again needs you to add a newline to the end of the input file
while (line := input()) != "":
    big_barcode.append(line)

print(solve_barcode("".join(big_barcode)))
