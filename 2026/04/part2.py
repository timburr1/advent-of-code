
# https://adventofcode.com/2026/day/4

def check_instruction_len(k: int, input: str) -> bool:

    for i in range(k):
        target = ''
        for j in range(i, len(input), k):
            if input[j] == '?':
                continue
            else:
                target = input[j]
                break

        for j in range(i, len(input), k):
            if input[j] == target or input[j] == '?':
                continue
            else:
                return False
            
    return True

def shortest_instruction(input: str) -> int: 
    for k in range(1, len(input)):
        if check_instruction_len(k, input):
            return k
    return len(input)

with open('2026/04/input.txt') as file:
    barcode = ""
    for line in file:
        barcode += line.strip()

print(str(shortest_instruction(barcode)))
