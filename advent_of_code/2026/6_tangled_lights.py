from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set
import networkx as nx
import matplotlib.pyplot as plt
from z3 import Ints, Solver, Abs, And, sat


def parse_data(lines):
    con_dict = {}
    for line in lines:
        id, cons = line.split("-")
        con_dict[id] = cons.split(",")


    return nx.Graph(con_dict)


def part1(data):
    G = data
    # nx.draw(G)
    # plt.show()
    center = nx.center(G)
    return center[0]


def part2(data):
    G = data
    
    d_node1 = nx.shortest_path_length(G, "1", "2026")
    d_node2 = nx.shortest_path_length(G, "2", "2026")
    d_node3 = nx.shortest_path_length(G, "3", "2026")

    

    s = Solver()

    x, y = Ints("x y")

    s.add(Abs(x - 47) + Abs(y-30) == d_node1)
    s.add(Abs(x - 29) + Abs(y-59) == d_node2)
    s.add(Abs(x - 56) + Abs(y-35) == d_node3)


    # returns multiple answrs and one of them will be correct, in my case 4
    while s.check() == sat:
        m = s.model()
        print(m[x], m[y])

        s.add(And(x != m[x], y != m[y]))

def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 6)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
