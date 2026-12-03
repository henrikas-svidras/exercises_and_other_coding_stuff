from argparse import ArgumentParser
from time import perf_counter
from collections import Counter
from math import prod

from utils.inputs import get_data_set, get_test_data_set


def parse_data(lines):
    return [int(line) for line in lines]


def part1(data):
    most_common = Counter(data).most_common(3)
    res = prod(value for value, count in most_common)
    return res


def part2(data):
    least_common = sorted(Counter(data).items(), key=lambda pair: pair[-1])[:3]
    res = prod(value for value, count in least_common)
    return res


def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 1)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
