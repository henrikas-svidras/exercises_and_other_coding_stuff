from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set
from utils.helpers import print_grid

from collections import deque
from utils.helpers import prod
from heapq import heappop, heappush

def parse_data(lines):
    regions = [[]]
    n_reg = 0
    for line in lines:
        if line:
            regions[n_reg].append(line)
        else:
            regions.append([])
            n_reg+=1

    region_maps = [{}]
    for n, region in enumerate(regions):
        for y, line in enumerate(region):
            for x, symb in enumerate(line):
                region_maps[n][x+y*1j] = symb
        if len(region_maps) < len(regions):
            region_maps.append({})
    
    
    return region_maps

def bfs(region, start):
    q = deque([(0, start)])
    visited = {start}

    while q:
        dist, coord = q.popleft()

        if region[coord] == "S":
            return dist


        for d in (1, -1, 1j, -1j):
            next_coord = coord + d

            if next_coord in region and region[next_coord] != "#" and next_coord not in visited:
                visited.add(next_coord)
                q.append((dist + 1, next_coord))

def part1(data):

    instructions = []
    
    for region in data:
        instruction_count = 0
        starts = tuple(key for key, value in region.items() if value == '@')

        for start in starts:
            d = bfs(region, start)
            instruction_count+=d
        instructions.append(instruction_count)



        # print_grid({complex(p.imag, p.real): trace for p, trace in region.items()})

    return prod(instructions)

def dist_to_shelter(region):
    distances = {coord: 0 for coord, tile in region.items() if tile == "S"}
    q = deque(distances)

    while q:
        coord = q.popleft()

        for d in (1, -1, 1j, -1j):
            next_coord = coord + d

            if  region[next_coord] != "#" and next_coord not in distances:
                distances[next_coord] = distances[coord] + 1
                q.append(next_coord)

    return distances


def bfs2(region, starts):

    distances = dist_to_shelter(region)
    remaining = max(distances[coord] for coord in starts)
    cnt = 0
    q = [(remaining, cnt, 0, starts)]
    visited = set()

    while q:
        _,_, dist, coords = heappop(q)

        if coords in visited:
            continue
        visited.add(coords)

        if all(region[coord] == "S" for coord in coords):
            return dist

        for d in (1, -1, 1j, -1j):
            next_coords = tuple(coord + d if region[coord + d] != '#' else coord for coord in coords)

            if next_coords not in visited:
                remaining = max(distances[coord] for coord in next_coords)
                cnt+=1
                heappush(q, (dist+1+remaining, cnt, dist +1, next_coords))

def part2(data):
    instructions = []
    
    for region in data:
        starts = tuple(key for key, value in region.items() if value == '@')

        d = bfs2(region, starts)
        instructions.append(d)


    return prod(instructions)



def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 10)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
