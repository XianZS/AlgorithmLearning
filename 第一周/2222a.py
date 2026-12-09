t = int(input())


def main():
    n = int(input())
    maps = list(map(int, input().split()))
    if 100 in maps:
        print("yes".upper())
    else:
        print("no".upper())


for _ in range(t):
    main()
