
# https://adventofcode.com/2026/day/5

buttons = []
values = set()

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

# print(buttons)

for a in range(len(buttons)):
    res1 = evaluate(buttons[a], 0)
    values.add(res1)

    for b in range(len(buttons)):
        res2 = evaluate(buttons[b], res1)
        values.add(res2)

        for c in range(len(buttons)):
            values.add(evaluate(buttons[c], res2))

print(values)
sum = 0

for v in values:
    sum += v

print(str(sum))