from collections import defaultdict

def part_a(input):
    data = input.splitlines()
    d = defaultdict(int)
    for x in data:
        d[int(x)] += 1

    top3 = sorted(d.items(), key=lambda pair: pair[1], reverse=True)[0:3]
    result = 1
    for k, _ in top3:
        result *= k
    return result

def part_b(input):
    data = input.splitlines()
    d = defaultdict(int)
    for x in data:
        d[int(x)] += 1

    top3 = sorted(d.items(), key=lambda pair: pair[1], reverse=False)[0:3]
    result = 1
    for k, _ in top3:
        result *= k
    return result
