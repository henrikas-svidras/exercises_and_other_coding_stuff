from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set


def parse_data(lines):
    return lines


def part1(data):
    pass


def part2(data):
    pass


def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input({YEAR}, {DAY})

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
