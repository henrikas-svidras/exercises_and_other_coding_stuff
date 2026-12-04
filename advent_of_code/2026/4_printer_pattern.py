from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set


def parse_data(lines):
    return lines


def part1(data):
    instrs = []
    for barcode in data:
        max_length = len(barcode)
        for length in range(1, max_length + 1):

            pieces = []

            for i in range(0, len(barcode), length):
                piece = barcode[i:i + length]
                pieces.append(piece)

            is_valid = True
            # print(pieces)
            pattern = list(pieces[0])
            
            for piece in pieces:
                for j in range(len(piece)):
                    if piece[j] == "?":
                        continue

                    if pattern[j] == "?":
                        pattern[j] = piece[j]

                    elif piece[j] != pattern[j]:
                        is_valid = False
                        break

                if not is_valid:
                    break
                        
            if is_valid:
                #print(length, pieces, is_valid)
                instrs.append(len(pieces[0]))
                break
            
        
            
    
    return sum(instrs)


def part2(data):
    single_line = "".join(data)
    return part1([single_line])


def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 4)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
