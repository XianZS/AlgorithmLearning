t = int(input())


def main():
    nums = list(map(int, input()))
    L = len(nums)
    res = 1
    j1, j2 = False, False
    for x in range(1, L - 1):
        if nums[x - 1] == nums[x + 1]:
            if nums[x - 1] != nums[x]:
                j1 = True
            else:
                pass
            if nums[x - 1] == nums[x]:
                j2 = True
            else:
                pass
    return res + j1 + j2


for _ in range(t):
    res = []
    res.append(main())
    print("\n".join(str(cho) for cho in res))
