"""
7
3
2 3 2
6
4 4 2 1 3 1
5
1 3 2 4 2
4
1 1 1 2
7
1 2 3 4 5 6 7
8
1 1 4 2 3 3 3 2
8
4 3 3 3 2 1 4 1
"""

from collections import Counter

t = int(input())


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    counter = Counter(nums)
    sets = sorted(set(nums), reverse=True)
    n = len(sets)
    res = []
    for x in range(n):
        if counter[sets[x]]:
            max_ll = counter[sets[x]]
            for y in range(x, n):
                max_l = min(max_ll, counter[sets[y]])
                counter[sets[y]] -= max_l
                res.extend([sets[y]] * max_l)
    print(" ".join(child for child in res))


for _ in range(t):
    main()
