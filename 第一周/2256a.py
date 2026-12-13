t = int(input())


def main():
    a, b, c = sorted(map(int, input().split()))
    if a + b < c:
        return b
    else:
        return c - a


res = []
for _ in range(t):
    res.append(str(main()))
print("\n".join(res))
