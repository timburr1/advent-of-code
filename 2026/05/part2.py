
# https://adventofcode.com/2026/day/5

from collections import deque

buttons = []
explored = set()
explored.add(0)
bfs_queue = deque([0])

def evaluate(button: str, start_val: int): 
    if button == 'oct':
        return int(format(start_val, 'o'))
    elif button == 'bksp':
        return 0 if start_val == 0 else int(start_val / 10) 
    elif button.startswith('*'):
        return start_val * int(button.replace('*', ''))
    elif button.startswith('/'):
        return int(start_val / int(button.replace('/', '')))
    elif button.find('->') > 0:
        # print(button)
        vals = button.split('->')
        return int(str(start_val).replace(vals[0], vals[1]))

    # button was just a number [A]:
    return start_val * 10 + int(button)

with open('2026/05/input.txt') as file:
    for line in file:
        # print(line.strip())
        buttons = line.strip().replace('[', '').replace(']', '').split(' ')

while len(bfs_queue) > 0:
    v = bfs_queue.pop()
    for b in buttons:
        eval = evaluate(b, v)
        if eval > 9999:
            continue

        if explored.__contains__(eval):
            continue
        else:
            explored.add(eval)
            bfs_queue.append(eval)

print(buttons)

sum = 0
for v in explored:
    sum += v
print(str(sum))