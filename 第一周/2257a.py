from collections import defaultdict

t = int(input())


def main():
    n, m = map(int, input().split())
    nums = defaultdict(bool)
    for _ in range(n):
        child = input()[:1]
        nums[child] = True
    # print(nums)
    j = True
    for _ in range(m):
        xxx = list(input().lower())
        for child in xxx:
            if not nums[child]:
                j = False
    if j:
        print("YES")
    else:
        print("NO")


for _ in range(t):
    main()
