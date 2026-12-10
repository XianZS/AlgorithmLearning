t = int(input())


def main():
    n, a, b = map(int, input().split())
    if a < b / 3:
        return n * a
    mod = n % 3
    c = n // 3
    if a * mod > b:
        return c * b + b
    else:
        return c * b + a * mod


res = []
for _ in range(t):
    res.append(str(main()))
print("\n".join(res))
