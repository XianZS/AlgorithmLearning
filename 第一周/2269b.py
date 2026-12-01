t = int(input())


def func(number):
    nums = list(map(int, str(number)))
    return sum(child * child for child in nums)


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    res = []
    for child in nums:
        number = child
        res.append([])
        while True:
            if number in res[-1]:
                break
            res[-1].append(number)
            number = func(number)
    print(res)
    maxs = [len(child) for child in res]
    max_l = max(maxs)
    some = [[] for _ in range(max_l)]
    for x in range(max_l):
        for y in range(n):
            if x < maxs[y]:
                some[x].append(res[y][x])
    result = 0
    for child in some:
        if len(child) != len(set(child)):
            result += 1
    print(f"[result]: {result}")


for _ in range(t):
    main()
