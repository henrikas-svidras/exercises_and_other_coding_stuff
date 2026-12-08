from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set


def parse_data(lines):
    seed = lines[0].split(" ")[1].strip()
    start = int(lines[1].split(" ")[2])
    length = int(lines[2].split(" ")[2])
    return seed, start, length


def part1(data):
    seed, start, pwd_length = data

    seed_length = len(seed)
    step = 0
    while seed_length < start+pwd_length:
        
        # print([0+step, 0+2*step+1])
        # print(seed[0+step:0+2*step+1])
        seed += seed[0+step:0+2*step+1][::-1]
        seed_length = len(seed)
        # print(seed)
        step += 1
    
    

    return seed[start-1:start+pwd_length-1]


def part2(data):
    seed, start, pwd_length = data

    start += 100000000000000
    seed_length = len(seed)

    step = 0
    while seed_length+step+1 <= start-1:
        step += 1
        seed_length += step

    pwd_step = 0
    while len(seed) <= 2*step:
        seed += seed[pwd_step:2*pwd_step+1][::-1]
        pwd_step += 1

    chunk = seed[step:2*step+1][::-1]
    offset = start-1 - seed_length
    # print(seed_length)

    return chunk[offset:offset+pwd_length]

def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 8)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
