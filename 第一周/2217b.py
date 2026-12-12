#
t = int(input())


def main():
    n, k = map(int, input().split())
    nums = list(map(int, input().split()))
    pi_index = int(input()) - 1
    pi = nums[pi_index]
    l_index, r_index, l, r, res = 0, n - 1, 0, 0, 0
    while l_index < pi_index:
        if nums[l_index] != pi:
            l += 1
            while nums[l_index] != pi:
                l_index += 1
        else:
            l_index += 1
    while r_index > pi_index:
        if nums[r_index] != pi:
            r += 1
            while nums[r_index] != pi:
                r_index -= 1
        else:
            r_index -= 1
    return str(max(l, r) * 2)


res = []
for _ in range(t):
    res.append(main())
print("\n".join(res))
