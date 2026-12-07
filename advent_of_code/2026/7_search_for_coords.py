from argparse import ArgumentParser
from time import perf_counter

from utils.inputs import get_data_set, get_test_data_set
from z3 import Int, Solver, sat, Reals

def parse_data(lines):
    splits = []
    for line in lines:
        splits . append (line.split(" "))
    # print(splits)


    return splits


def part1(splits):
    locs = {}
    # part 1 block
    while splits:
        remaining = len(splits)

        for i in range(remaining):
            loc = splits.pop(0)
            if "at" in loc:
                l = loc[3].split(",")
                locs[loc[0]] = int(l[0]), int(l[1])       
            elif "from" in loc and loc[4] in locs:
                d = loc[2].split(",")
                locs[loc[0]] = locs[loc[4]][0] + int(d[0].replace("+", "")), locs[loc[4]][1] + int(d[1].replace(",", ""))
            elif "between" in loc and loc[3] in locs and loc[5] in locs:
                locs[loc[0]] = ((locs[loc[3]][0] + locs[loc[5]][0]) // 2, (locs[loc[3]][1] + locs[loc[5]][1]) // 2)

            # # part 2 block: reversing: didnt work, not needed
            # elif "from" in loc and loc[0] in locs:
            #     d = loc[2].split(",")
            #     locs[loc[4]] = locs[loc[0]][0] - int(d[0]),locs[loc[0]][1] - int(d[1])
            # elif "between" in loc and loc[0] in locs and loc[5] in locs:
            #     locs[loc[3]] = 2 * locs[loc[0]][0] - locs[loc[5]][0],2 * locs[loc[0]][1] - locs[loc[5]][1]

            # elif "between" in loc and loc[0] in locs and loc[3] in locs:
            #     locs[loc[5]] = 2 * locs[loc[0]][0] - locs[loc[3]][0],2 * locs[loc[0]][1] - locs[loc[3]][1]

            else:
                splits.append(loc)

        if len(splits) == remaining:
            break


    return locs["SHOVEL"]


def part2(data):
    solver = Solver()
    locs = {}

    for loc in data:
        if not loc or not loc[0]:
            continue
        
        x, y = Reals(f"{loc[0]}_x {loc[0]}_y")

        if "at" in loc:
            l = loc[3].split(",")  
            a, b = int(l[0]), int(l[1]) 
            solver.add(x == a, y == b)

        elif "from" in loc:
            d = loc[2].split(",")
            dx, dy = int(d[0]), int(d[1])
            a, b = Reals(f"{loc[4]}_x {loc[4]}_y")
            solver.add(x == a + dx, y == b + dy)

        elif "between" in loc:
            a, b = Reals(f"{loc[3]}_x {loc[3]}_y")
            c, d = Reals(f"{loc[5]}_x {loc[5]}_y")
            solver.add(x == (a + c)/2, y == (b + d)/2)

    if solver.check() == sat:
        model = solver.model()
        x, y = Reals("X_x X_y")

        return model.eval(x), model.eval(y)
    else:
        print("rip")



def main():
    parser = ArgumentParser()
    parser.add_argument("--example", action="store_true", help="Use the puzzle example")
    args = parser.parse_args()

    load_input = get_test_data_set if args.example else get_data_set
    lines = load_input(2026, 7)

    for number, solve in enumerate((part1, part2), start=1):
        data = parse_data(lines.copy())
        start = perf_counter()
        result = solve(data)
        elapsed = perf_counter() - start
        print(f"Part {number}: {result} ({elapsed:.2f}s)")


if __name__ == "__main__":
    main()
