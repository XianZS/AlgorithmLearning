from collections import defaultdict

t = int(input())


def main():
    n, m = map(int, input().split())
    p = input()
    q = input()
    # print("s" in p)
    if "s" in p and "i" in p and "x" in p:
        ps, qs = defaultdict(int), defaultdict(int)
        for child in p:
            ps[child] += 1
        for child in q:
            qs[child] += 1
        ps["s"] -= 1
        ps["i"] -= 1
        ps["x"] -= 1
        for k, v in ps.items():
            qs[k] -= v
        # print(ps, qs)
        for k, v in qs.items():
            if v != 0:
                print("no".upper())
                return
        print("yes".upper())
        # print(ps, qs)
        return

    print("no".upper())
    return


for _ in range(t):
    main()
