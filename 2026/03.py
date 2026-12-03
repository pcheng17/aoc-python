from collections import defaultdict
from itertools import combinations

def part_a(input):
    data = input.splitlines()
    verts = {(i, j) for i, row in enumerate(data) for j, c in enumerate(row) if c == '#'}
    result = 0

    for i, row in enumerate(data):
        cols = [j for j, c in enumerate(row) if c == '#']
        for (a, b) in combinations(cols, 2):
            d = b - a
            if (i + d, a) in verts and (i + d, b) in verts:
                result += 1

    return result

def part_b(input):
    data = input.splitlines()
    verts = {(i, j) for i, row in enumerate(data) for j, c in enumerate(row) if c == '#'}
    result = 0

    for (a,b), (c,d) in combinations(verts, 2):
        di = c - a
        dj = d - b
        for ri, rj in ((-dj, di), (dj, -di)):
            if (a + ri, b + rj) in verts and (c + ri, d + rj) in verts:
                result += 1

    return result // 4
