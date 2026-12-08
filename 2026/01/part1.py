# https://adventofcode.com/2026/day/1

map = dict()

with open('2026/01/input.txt') as file:
    for line in file:
        line = line.strip()
        # print(line)
        if line in map:
            map[line] += 1
        else:
            map[line] = 1

sorted_dict = dict(sorted(map.items(), key=lambda item: item[1], reverse=True))

print(int(list(sorted_dict.keys())[0]) * int(list(sorted_dict.keys())[1]) * int(list(sorted_dict.keys())[2]))