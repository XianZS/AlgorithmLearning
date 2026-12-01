from collections import defaultdict

t = int(input())


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    dnums = defaultdict(list)
    for x in range(n - 4):
        number = nums[x] + nums[x + 2] - nums[x + 4]
        dnums[number].append((x, x + 2, x + 4))
    res = 0
    for k, v in dnums.items():
        L = len(v)
        if L == 1:
            continue
        for x in range(L - 1):
            for y in range(x, L):
                j = True
                for child in v[x]:
                    if child in v[y]:
                        j = False
                        break
                if j:
                    res += 1
    print(res)


for _ in range(t):
    main()
