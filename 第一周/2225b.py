t = int(input())


def main():
    nums = list(input())
    n = len(nums)
    res = 0
    for x in range(n - 1):
        if nums[x] == nums[x + 1]:
            res += 1
        else:
            pass
    if res <= 2:
        print("yes".upper())
    else:
        print("no".upper())


for _ in range(t):
    main()
