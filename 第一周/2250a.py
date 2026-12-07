t = int(input())


def main():
    n = int(input())
    ws = list(map(int, input().split()))
    if n & 1:
        print("no".upper())
        return
    ls, rs = [], []
    for x in range(n):
        if x & 1 == 0:
            ls.append(ws[x])
        else:
            rs.append(ws[x])
    if min(ls) > max(rs) + 1:
        print("yes".upper())
    else:
        print("no".upper())


for _ in range(t):
    main()
