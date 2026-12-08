
# https://adventofcode.com/2026/day/3

grid = []

def count_squares(grid) -> int:
    count = 0

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != '#':
                continue

            for i in range(1, min( len(grid[y]) - x, len(grid) - y )):
                if grid[y+i][x] == '#' and grid[y][x+i] == '#' and grid[y+i][x+i] == '#':
                    count += 1
                    print(str(x) + ", " + str(y) + " - " + str(x+i) + ", " + str(y+i))
            
    return count

with open('2026/03/input.txt') as file:
    for line in file:
        line = line.strip()
        # print(line)
        grid.append(line)

print(str(count_squares(grid)))
