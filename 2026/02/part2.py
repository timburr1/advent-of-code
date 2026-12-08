
# https://adventofcode.com/2026/day/2

def calculate_distance(input: str) -> int:
    total_dist = 0

    track = 'oygbvr'
    start = 'r'
    for i in range(len(input)):
        end = input[i]

        start_pos = track.find(start)
        end_pos = track.find(end)

        if start_pos < end_pos:
            total_dist += end_pos - start_pos
        else:
            total_dist += 6 - (start_pos - end_pos)

        start = end

    return total_dist

def sort_line(input: str) -> str:
    result = ""

    result += "r" * input.count("r")
    result += "v" * input.count("v")
    result += "b" * input.count("b")
    result += "g" * input.count("g")
    result += "y" * input.count("y")
    result += "o" * input.count("o")

    return result

with open('2026/02/input.txt') as file:
    for line in file:
        line = sort_line(line.strip())
        # print(line)
        # print(line + ": " + str(calculate_distance(line)))
        print(str(calculate_distance(line)))
       