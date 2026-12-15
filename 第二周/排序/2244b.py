t = int(input())


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    if n == 1:
        return "yes".upper()
    p1, p2, add = 0, 1, 0
    add = nums[p1] - 1
    nums[p1] = 1
    while True:
        # print(nums, add, p1)
        if nums[p1] < nums[p2]:
            add = add + nums[p2] - (nums[p1] + 1)
            nums[p2] = nums[p1] + 1
        elif nums[p1] == nums[p2]:
            if add:
                add -= 1
                nums[p2] = nums[p2] + 1
            else:
                return "no".upper()
        elif nums[p1] > nums[p2]:
            if nums[p1] < nums[p2] + add:
                add = add - (nums[p1] + 1 - nums[p2])
                nums[p2] = nums[p1] + 1
            else:
                return "no".upper()
        p1, p2 = p1 + 1, p2 + 1
        if p2 >= n:
            break
    return "yes".upper()


res = []
for _ in range(t):
    res.append(main())
print("\n".join(res))
