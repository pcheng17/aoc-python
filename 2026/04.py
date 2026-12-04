def minimum_barcode(word):
    for m in range(1, len(word)+1):
        d = dict()
        fail = False
        for i, c in enumerate(word):
            if c == '?':
                continue
            x = i % m
            if x not in d:
                d[x] = c
            else:
                if d[x] != c:
                    fail = True
                    break
        if not fail:
            return m
    return 0

def part_a(input):
    return sum([minimum_barcode(word) for word in input.splitlines()])

def part_b(input):
    return minimum_barcode(''.join(input.splitlines()))

