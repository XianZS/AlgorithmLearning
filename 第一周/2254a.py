t = int(input())


def main():
    a, b, c = sorted(map(int, input().split()))
    if a == b or a == c or b == c:
        return 0
    return min(b - a, c - b)


res = []
for _ in range(t):
    res.append(str(main()))
print("\n".join(res))
