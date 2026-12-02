from collections import Counter 
from math import prod

def original(ids: str):
    c = Counter(ids).most_common()

    most = 1
    for id in c[:3]:
        most *= int(id[0])

    print(most)

    least = 1
    for id in c[-3:]:
        least *= int(id[0])

    print(least)

def claude(ids: str):
    ranked = Counter(ids).most_common()
    most = prod(value for value, _ in ranked[:3])
    least = prod(value for value, _ in ranked[-3:])
    print(most)
    print(least)

if __name__ == "__main__":
    with open("2026/inputs/puzzle_1.txt", "r") as f:
        ids = [int(line) for line in f.read().split()]
    
    original(ids)
    claude(ids)
    
    
