from collections import deque

t = int(input())


def main():
    n, m = map(int, input().split())
    ns = deque(sorted(map(int, input().split())))
    ms = deque(sorted(map(int, input().split())))


res = []
for _ in range(t):
    res.append(main())
print("\n".join(res))
