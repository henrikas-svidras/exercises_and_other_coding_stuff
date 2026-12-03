from argparse import ArgumentParser
from itertools import combinations
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set


def parse_data(lines):
    return {
        x + y * 1j
        for y, line in enumerate(lines)
        for x, value in enumerate(line)
        if value == "#"
    }



def part1(points):
    squares = set()

    for corn1, corn3 in combinations(points, 2):
        if corn1.real > corn3.real:
            corn1, corn3 = corn3, corn1

        diagonal = corn3 - corn1
        if diagonal.real <= 0 or diagonal.imag != diagonal.real:
            continue

        corn2 = corn1 + diagonal.real
        corn4 = corn1 + diagonal.imag * 1j
        if corn2 in points and corn4 in points:
            squares.add((corn1, corn2, corn3, corn4))

    return len(squares)


def part2(points):
    squares = set()

    for corn1, corn3 in combinations(points, 2):
        diagonal = corn3 - corn1
        midpoint = (corn1 + corn3) / 2

        rotate = diagonal * 1j / 2

        corn2 = midpoint + rotate
        corn4 = midpoint - rotate
        if corn2 in points and corn4 in points:
            squares.add(frozenset((corn1, corn2, corn3, corn4)))

    return len(squares)


def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 3)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
