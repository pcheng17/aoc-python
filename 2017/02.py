from itertools import combinations

def part_a(input):
    data = input.splitlines()
    result = 0
    for line in data:
        nums = list(map(int, line.split()))
        mx = nums[0]
        mn = nums[0]
        for x in nums:
            if x > mx:
                mx = x
            if x < mn:
                mn = x
        result += (mx - mn)
    return result

def divisible(a, b):
    if (a // b) * b == a:
        return a // b
    elif (b // a) * a == b:
        return b // a
    else:
        return 0

def part_b(input):
    data = input.splitlines()
    result = 0
    for line in data:
        nums = list(map(int, line.split()))
        for c in combinations(nums, 2):
            result += divisible(c[0], c[1])
    return result


