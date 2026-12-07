t = int(input())


def main():
    n, k = map(int, input().split())
    c = n // k
    dnums = list(map(int, input()))
    nums = []
    p = 0
    for _ in range(c):
        now = []
        for _ in range(k):
            now.append(dnums[p])
            p += 1
        nums.append(now)
    res = 0
    for child in nums:
        if 0 in child:
            pass
        else:
            res += 1
    print(res)


for _ in range(t):
    main()
