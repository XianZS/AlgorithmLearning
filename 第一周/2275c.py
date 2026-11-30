from collections import defaultdict

t = int(input())


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    res = defaultdict(int)
    dnums = defaultdict(list)
    for x in range(n - 4):
        number = nums[x] + nums[x + 2] - nums[x - 4]
        if x in dnums[number] or x + 2 in dnums[number] or x + 4 in dnums[number]:
            continue
        dnums[number].append(x)
        dnums[number].append(x + 2)
        dnums[number].append(x + 4)
        res[number] += 1
    # print(dnums)
    print(res)


for _ in range(t):
    main()
