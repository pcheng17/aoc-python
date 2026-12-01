def part_a(input):
    data = input.splitlines()
    input = data[0]
    n = len(input)
    result = 0
    for i in range(n):
        if input[i] == input[(i+1) % n]:
            result += int(input[i])
    return result

def part_b(input):
    data = input.splitlines()
    input = data[0]
    n = len(input)
    d = n // 2
    result = 0
    for i in range(n):
        if input[i] == input[(i+d) % n]:
            result += int(input[i])
    return result

