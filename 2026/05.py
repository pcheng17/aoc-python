def _replace_or_append_with_generic(x, y):
    if x == 0:
        return y
    else:
        return 10 * x + y

def _replace_digits_with_generic(x, a, b):
    return int(str(x).replace(str(a), str(b)))

def replace_or_append_with_9(x):
    return _replace_or_append_with_generic(x, 9)

def replace_or_append_with_3(x):
    return _replace_or_append_with_generic(x, 3)

def replace_0_with_4(x):
    return _replace_digits_with_generic(x, 0, 4)

def replace_1_with_9(x):
    return _replace_digits_with_generic(x, 1, 9)

def divide_by_3(x):
    return x // 3

def multiply_by_6(x):
    return x * 6

def bksp(x):
    if x < 10:
        return 0
    return int(str(x)[:-1])

def multiply_by_9(x):
    return x * 9

def get_octal(x):
    return int(f'{x:o}')

def part_a(input):
    ops = [replace_or_append_with_9, replace_or_append_with_3, replace_0_with_4, divide_by_3, multiply_by_6, bksp, multiply_by_9, get_octal, replace_1_with_9]
    seen = {0}
    frontier = {0}
    for _ in range(3):
        frontier = {f(x) for x in frontier for f in ops}
        seen |= frontier
    return sum(seen)

def part_b(input):
    ops = [replace_or_append_with_9, replace_or_append_with_3, replace_0_with_4, divide_by_3, multiply_by_6, bksp, multiply_by_9, get_octal, replace_1_with_9]
    seen = {0}
    frontier = {0}
    while True:
        frontier = {f(x) for x in frontier for f in ops}
        frontier = {x for x in frontier if x < 10000} - seen
        if not frontier:
            return sum(seen)
        seen |= frontier
