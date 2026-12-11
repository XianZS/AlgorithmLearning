t = int(input())


def main():
    x, y = map(int, input().split())
    if x & 1 and y & 1:
        print("no".upper())
    else:
        print("yes".upper())


for _ in range(t):
    main()
