def advance(idx, segment, c):
    n = len(segment)
    idx = (idx + 1) % n
    step = 1
    while segment[idx] != c:
        idx = (idx + 1) % n
        step += 1
    return idx, step

def predicate(x):
    if x == 'r':
        return 0
    elif x == 'v':
        return 1
    elif x == 'b':
        return 2
    elif x == 'g':
        return 3
    elif x == 'y':
        return 4
    elif x == 'o':
        return 5
    else:
        return 6

def part_a(input):
    data = input.splitlines()
    program = data[0]
    segment = 'roygbv'

    idx = 0
    result = 0
    for c in program:
        idx, step = advance(idx, segment, c)
        result += step
    return result

def part_b(input):
    data = input.splitlines()
    program = data[0]
    segment = 'roygbv'

    idx = 0
    result = 0
    for c in sorted([c for c in program], key=lambda x: predicate(x)):
        idx, step = advance(idx, segment, c)
        result += step
    return result
