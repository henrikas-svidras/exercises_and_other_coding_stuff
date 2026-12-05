from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set
import re
from itertools import product

def parse_data(lines):
    buttons = lines[0].split(" ")
    return buttons

def press(value, button) -> int:
    op = button[1:-1]  # Remove brackets

    if op.isdecimal():
        return int(str(value) + op)
    
    elif op.startswith("*"):
        return value * int(op[1:])
    
    elif op.startswith("/"):
        return value // int(op[1:])
    
    elif "->" in op:
        old, new = op.split("->")
        return int(str(value).replace(old, new))
    
    elif op == "oct":
        return int(format(value, "o"))
    
    elif op == "bksp":
        return value // 10


def part1(data):
    value = 0
    numbers = set([0])
    perms = product(data, repeat=3)
    for button1, button2, button3 in perms:
        # print(button1, button2, button3)
        value = press(value,    button1)
        value = press(value, button2)
        value = press(value, button3)
        numbers.add(value)
        value = 0
    return sum(numbers)


def part2(data):

    numbers = set([0])
    candidates = [0]

    while candidates:
        value = candidates.pop()
        for button in data:
            new_value = press(value, button)

            if new_value >= 10000: 
                continue

            if new_value not in numbers:
                numbers.add(new_value)
                candidates.append(new_value)



    return sum(numbers)



def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 5)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
