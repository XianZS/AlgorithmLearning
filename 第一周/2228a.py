from collections import Counter

t = int(input())


def main():
    n = int(input())
    nums = Counter(map(int, input().split()))
    c0, c1, c2 = nums[0], nums[1], nums[2]
    res = min(c1 - c2)
    c1, c2 = c1 - res, c2 - res
    return c0 + res + max(c1, c2) // 3


res = []
for _ in range(t):
    res.append(str(main()))
print("\n".join(res))
