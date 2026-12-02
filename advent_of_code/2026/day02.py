from argparse import ArgumentParser
from time import perf_counter

from collections import Counter

from utils.inputs import get_data_set, get_test_data_set


def parse_data(lines):
    parsed = []
    for color in lines[0]:
        if color == "r":
            parsed.append(0)
        elif color == "o":
            parsed.append(1)
        elif color == "y":
            parsed.append(2)
        elif color == "g":
            parsed.append(3)
        elif color == "b":
            parsed.append(4)
        elif color == "v":
            parsed.append(5)
    return parsed


def part1(data):
    res = 0
    curr = 0
    for n, move in enumerate(data):
        dist = (move - curr) % 6
        res += dist or 6
        curr = move
        #print(res)
    return res


def part2(data):
    counts = Counter(data)
    curr = 0
    res = 0

    while counts:
        move = max(counts, key=lambda col: (col - curr) % 6 or 6)
        dist = (move - curr) % 6 or 6
        instr_count = counts.pop(move)
        res += dist + (instr_count - 1) * 6
        curr = move

    return res

def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 2)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
