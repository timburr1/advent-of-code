
# https://adventofcode.com/2026/day/3

grid = []

def count_squares(grid) -> int:
    count = 0

    for y1 in range(len(grid)):
        for x1 in range(len(grid[y1])):
            # Pick any two trees as one side of the square. The vector between them is (dx, dy). Rotating that vector 90° gives (-dy, dx), and that tells you exactly where the other two corners would have to be. Then you just check whether trees are there.
            if grid[y1][x1] != '#':
                continue

            for y2 in range(y1, len(grid)):
                for x2 in range(x1+1, len(grid[y2])):
                    if grid[y2][x2] != '#':
                        continue

                    dx = x2 - x1
                    dy = y2 - y1

                    if y1 + dx < 0 or y1 + dx >= len(grid):
                        continue
                    if x1 - dy < 0 or x1 - dy >= len(grid[0]):
                        continue
                    if y2 + dx < 0 or y2 + dx >= len(grid):
                        continue
                    if x2 - dy < 0 or x2 - dy >= len(grid[0]):
                        continue
                    
                    if grid[y1 + dx][x1 - dy] == '#' and grid[y2 + dx][x2 - dy] == '#':
                        count += 1
    return count

with open('2026/03/input.txt') as file:
    for line in file:
        line = line.strip()
        # print(line)
        grid.append(line)

print(str(count_squares(grid)))
