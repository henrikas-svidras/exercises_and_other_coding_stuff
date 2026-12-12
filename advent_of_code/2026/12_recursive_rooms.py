from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set
from collections import deque
from utils.helpers import print_grid
from heapq import heappush, heappop
from itertools import count
from itertools import combinations

def parse_data(lines):
    rooms_mundane = {}
    rooms_recursive = {}
    lines = deque(lines)

    while lines:
        line = lines.popleft()
        if line.startswith("Room"):
            room = line[6]
            mundane_y = recursive_y = 0
            rooms_mundane[room] = {}
            rooms_recursive[room] = {}
            continue
        elif not line:
            continue
        if line[0] in "#.":
            grid, y = rooms_mundane[room], mundane_y
            mundane_y += 1
        else:
            grid, y = rooms_recursive[room], recursive_y
            recursive_y += 1
        for x, symb in enumerate(line):
            grid[complex(x, y)] = symb

    return rooms_mundane, rooms_recursive

def bfs(room, start, end):
    q = deque([(0, start)])
    visited = {start}

    while q:
        dist, coord = q.popleft()

        if coord == end:
            return dist


        for d in (1, -1, 1j, -1j):
            next_coord = coord + d

            if next_coord in room and room[next_coord] != "#" and next_coord not in visited:
                visited.add(next_coord)
                q.append((dist + 1, next_coord))

    return float("inf")

def dijkstra(room, start, end, costs=None, entry=None, exit=None):
    cnt = 0
    dist = 0
    q = [(dist, cnt, start, entry)]
    visited = set()

    while q:
        dist, _, coord, entry = heappop(q)

        if (coord, entry) in visited:
            continue
        visited.add((coord, entry))

        if coord == end:
            return dist + costs[room[coord]][entry, exit] if costs else dist

        for d in (1, -1, 1j, -1j):
            if d == entry:
                continue
            next_coord = coord + d

            if next_coord in room and room[next_coord] != "#" and (next_coord, d*-1) not in visited:
                cost = costs[room[coord]][entry,d] if costs else 0
                if cost == float("inf"):
                    continue
                cnt+=1
                heappush(q, (dist+cost+1, cnt, next_coord, d*-1))

    return float("inf")



def part1(data):
    rooms_mundane, rooms_recursive = data
    room_pass_dists = {}

    max_x = max(p.real for p in rooms_mundane["T"])
    max_y = max(p.imag for p in rooms_mundane["T"])

    paths = [p for p, symb in rooms_mundane["T"].items() if symb == "."]
        

    left = [p for p in paths if p.real == 0][0]
    right = [p for p in paths if p.real == max_x][0]
    up = [p for p in paths if p.imag == 0][0]
    down = [p for p in paths if p.imag == max_y][0]


    doors = {-1: left, 1: right, -1j: up, 1j: down, }

    for room, grid in rooms_mundane.items():

        room_pass_dists[room] = {}

        for a, b in combinations(doors, 2):
            cost = bfs(grid, doors[a], doors[b])
            room_pass_dists[room][a, b] = cost
            room_pass_dists[room][b, a] = cost


    # room = rooms_recursive["T"]

    # starts = [p for p in room if p.real == 0]
    # ends = {p for p in room if p.real == max_x}
    # dists = []
    # for start in starts:
    #     for end in ends:
    #         dist = dijkstra(room, start, end, room_pass_dists)
    #         if dist!=float("inf"):
    #             dists.append(dist)

    # return min(dists)

    for _ in range(9):
        new_costs = {}

        for room, grid in rooms_recursive.items():
            new_costs[room] = {}

            for a, b in combinations(doors, 2):
                cost = dijkstra(grid, doors[a], doors[b], room_pass_dists, a, b)
                new_costs[room][a, b] = cost
                new_costs[room][b, a] = cost

        room_pass_dists = new_costs

    return room_pass_dists["T"][-1, 1]


def part2(data):
    pass


def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 12)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
