from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set
from utils.helpers import print_grid
from collections import defaultdict

def parse_data(lines):
    positions = defaultdict(lambda:"#")
    for y,line in enumerate(lines):
        for x,trace in enumerate(line):
            positions[x+y*1j] = trace
    length = len(line)
    height = len(lines)
    return positions, length, height

def score(val, x, y):
    scores = {
        "|":2,
        "-":3,
        "F":5,
        "7":7,
        "L":11,
        "J":13
    }
    return scores[val]*(1+y+1000*x) if val in scores else 0

def part1(data, for_p2=False):
    grid, l , h = data
    # print(l, h)
    left, right, up, down = -1,1,-1j,1j

    board_positions = list(grid)
    is_changed = True
    while is_changed:
        is_changed = False
        for p in board_positions:
            if grid[p] != ".":
                continue

            left_tile = grid[p + left]
            right_tile = grid[p + right]
            up_tile = grid[p + up]
            down_tile = grid[p + down]

            left_connector = left_tile in "-FL"
            right_connector = right_tile in "-7J"
            up_connector = up_tile in "|F7"
            down_connector = down_tile in "|LJ"

            left_blocked = left_tile != "." and not left_connector
            right_blocked = right_tile != "." and not right_connector
            up_blocked = up_tile != "." and not up_connector
            down_blocked = down_tile != "." and not down_connector

            if (right_connector and down_connector) or (left_blocked and up_blocked):
                grid[p] = "F"
            elif (left_connector and down_connector) or (right_blocked and up_blocked):
                grid[p] = "7"
            elif (left_connector and up_connector) or (right_blocked and down_blocked):
                grid[p] = "J"
            elif (right_connector and up_connector) or (left_blocked and down_blocked):
                grid[p] = "L"
            elif (left_connector and right_connector) or (up_blocked and down_blocked):
                grid[p] = "-"
            elif (up_connector and down_connector) or (left_blocked and right_blocked):
                grid[p] = "|"
            else:
                continue

            is_changed = True



    # print_grid({complex(p.imag, p.real): trace for p, trace in grid.items()})
    if not for_p2:
        res = 0
        for p, k in grid.items():
            res+= score(k, p.real, p.imag)
        return res
    else:
        return grid


def check_illegal(grid):
    left, right, up, down = -1,1,-1j,1j

    for p in list(grid):
        tile = grid[p]
        if tile in ".#":
            continue
        
        left_tile = grid[p + left]
        right_tile = grid[p + right]
        up_tile = grid[p + up]
        down_tile = grid[p + down]

        if left_tile!= "." and ((tile in "-7J")!= (left_tile in "-FL")):
            return True

        if right_tile!= "." and ((tile in "-FL")!= (right_tile in "-7J")):
            return True

        if up_tile!= "."  and ((tile in "|LJ")!= (up_tile in "|F7")):
            return True

        if down_tile!= "." and ((tile in "|F7") != (down_tile in "|LJ")):
            return True

    return False

def check_for_single_loop(grid):

    start = 0+0*1j

    current = start
    previous = None
    visited = set()
    while current not in visited:
        visited.add(current)
        tile = grid[current]

        if tile == "|":
            first, second = -1j, 1j
        elif tile == "-":
            first, second = -1, 1
        elif tile == "F":
            first, second = 1j, 1
        elif tile == "7":
            first, second = 1j, -1
        elif tile == "L":
            first, second = -1j, 1
        elif tile == "J":
            first, second = -1j, -1
        else:
            return False

        next_position = current + first
        if next_position == previous:
            next_position = current + second

        previous = current
        current = next_position

    trace_count = 0
    for tile in grid.values():
        if tile in "|-F7LJ":
            trace_count += 1

    return current == start and len(visited) == trace_count

def has_closed_loop(grid):
    visited = set()

    for start in list(grid):
        if start in visited or grid[start] in ".#":
            continue

        current = start
        previous = None

        while current not in visited:
            tile = grid[current]

            if tile == "|":
                first, second = -1j, 1j
            elif tile == "-":
                first, second = -1, 1
            elif tile == "F":
                first, second = 1j, 1
            elif tile == "7":
                first, second = 1j, -1
            elif tile == "L":
                first, second = -1j, 1
            elif tile == "J":
                first, second = -1j, -1
            else:
                break

            visited.add(current)

            next_position = current + first
            if next_position == previous:
                next_position = current + second

            previous = current
            current = next_position

        if current == start:
            return True

    return False

def part2(data):
    grid, width, height = data

    def search(grid):
        grid = part1((grid, width, height), for_p2=True)

        if check_illegal(grid):
            return None

        damaged = [p for p in grid if grid[p] == "."]

        if not damaged:
            if check_for_single_loop(grid):
                return grid
            return None

        if has_closed_loop(grid):
            return None

        p = damaged[0]
        for shape in "|-F7LJ":
            cand = grid.copy()
            cand[p] = shape

            repaired = search(cand)
            if repaired is not None:
                return repaired

        return None
    
    repaired = search(grid.copy())
    if repaired is None:
        return None

    # print_grid({complex(p.imag, p.real): repaired[p] for p in grid})

    res = 0
    for p, k in repaired.items():
        res+= score(k, p.real, p.imag)
    return res

def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 9)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
