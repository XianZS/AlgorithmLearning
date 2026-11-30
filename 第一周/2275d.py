t = int(input())


def func():
    a, b, c = map(int, input().split())


def main():
    n, k = map(int, input().split())
    for _ in range(n):
        func()


for _ in range(t):
    main()
