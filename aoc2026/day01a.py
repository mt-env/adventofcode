# read input
ids: list[int] = []

while True:
    # append a newline to the end of the `input` file
    # i should probably just read the file lmao
    line = input()
    if line == "":
        break
    ids.append(int(line))

freqs: dict[int, int] = {}

for id in ids:
    if id in freqs:
        freqs[id] += 1
    else:
        freqs[id] = 1


list_freqs: list[tuple[int, int]] = list(dict.items(freqs));
list_freqs.sort(key=lambda x: x[1], reverse=True)

print(list_freqs[0][0] * list_freqs[1][0] * list_freqs[2][0])

