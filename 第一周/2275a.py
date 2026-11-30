t = int(input())


def main():
    x, y, r = map(int, input().split())
    print(x, y - r)


for _ in range(t):
    main()
