from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set

def parse_data(lines):
    return lines


def part1(data,acc=2026):
    for line in data:
        op = line.split(" = ")[1]
        pred = ""
        if "if" in op:
            pred = " else acc"
        acc = eval(op+pred)
        # print(acc)
    
    return acc

def part2(data, acc=2026):
    possible_ranges = [(acc, acc)]
    for i, line in enumerate(reversed(data)):
        op = line.split(" = ")[1]
        if op[0:3] == "acc":
            op = op.replace(" + ", " - ") if " + " in op else op.replace(" - ", " + ")
        if_stat = ""
        acc_stat = op
        if "if" in op:
            split = op.split("if")
            if_stat = split[1]
            acc_stat = split[0]

        next_values = set()

        new_possible_ranges = []
        while possible_ranges:
            rng = possible_ranges.pop()
            low, high = rng[0], rng[1]

            new_low = eval(acc_stat.replace("acc", "low"))
            new_high = eval(acc_stat.replace("acc", "high"))
            new_low, new_high = sorted((new_low, new_high))

            if not if_stat:
                new_possible_ranges.append((new_low, new_high))
            else:
                _, comparison, limit = if_stat.split()
                limit = int(limit)

                if comparison == "<":
                    new_high = min(new_high, limit-1)
                    low = max(low, limit)

                elif comparison == ">":
                    new_low = max(new_low, limit+1)
                    high = min(high, limit)

                if new_low <= new_high:
                    new_possible_ranges.append((new_low, new_high))

                if low <= high:
                    new_possible_ranges.append((low, high))


        # print(i, len(possible_values), "/", len(data))

        for low, high in sorted(new_possible_ranges):
            if possible_ranges and low <= possible_ranges[-1][1]+1:
                previous_low, previous_high = possible_ranges[-1]
                possible_ranges[-1] = (previous_low, max(previous_high, high))
            else:
                possible_ranges.append((low, high))
        # print(i)



    return sum(high - low + 1 for low, high in possible_ranges)


def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 11)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
