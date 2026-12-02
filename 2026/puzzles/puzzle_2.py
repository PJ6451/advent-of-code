from itertools import cycle
from collections import defaultdict

COLORS = "roygbv"

def calc_distance(program: str) -> int:
    waypoints = cycle(COLORS)
    distance = 0
    next(waypoints)
    for p in program:
        d = 1
        while p != next(waypoints):
            d += 1
        distance += d
    return distance

def find_longest_program(program: str) -> str:
    d = defaultdict(int)
    for w in program:
        d[w] += 1

    return d['r'] * 'r' + d['v'] * 'v' + d['b'] * 'b' + d['g'] * 'g' + d['y'] * 'y' + d['o'] * 'o'

def original(program: str):
    distance = calc_distance(program)
    
    print(f"total: {distance}")

    new_program = find_longest_program(program)

    distance = calc_distance(new_program)
    print(f"total: {distance}")

def claude_calc_distance(program: str, start: str = "r") -> int:
    pos = COLORS.index(start)
    total = 0
    for c in program:
        target = COLORS.index(c)
        total += (target - pos - 1) % 6 + 1
        pos = target
    return total

def claude_find_longest_program(program: str) -> str:
    # Greedy from red: use up each color, then step backwards around the cycle
    return "".join(sorted(program, key="rvbgyo".index))


def claude(program: str):
    print(claude_calc_distance(program))
    print(claude_calc_distance(claude_find_longest_program(program)))

if __name__ == "__main__":
    with open("2026/inputs/puzzle_2.txt", "r") as f:
        program = f.read().strip()
    
    original(program)
    claude(program)


    