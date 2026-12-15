from collections import Counter

t = int(input())


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    if 0 not in nums or (nums.count(0) > 1 and 1 not in nums):
        return "no".upper()
    return "yes".upper()


res = []
for _ in range(t):
    res.append(main())
print("\n".join(res))
