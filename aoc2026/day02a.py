line = input()

def path_iter():
    n = 0
    path = "roygbv"
    while True:
        yield (path[n % len(path)], n)
        n += 1

evil_giant_string = path_iter()

curr_char, curr_dist = "r", 0
for ch in line:
    # print(f"current step: {ch}")
    # we need to skip to the next occurrence if we're already at it
    if curr_char == ch:
        (path_char, step) = next(evil_giant_string)
    while True:
        (path_char, step) = next(evil_giant_string)
        # print(f"searching for {ch}, at {path_char} on step {step}")
        if path_char == ch:
            curr_char = path_char
            curr_dist = step
            break
print(curr_dist)
