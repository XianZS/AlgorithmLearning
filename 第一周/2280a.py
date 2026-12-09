t = int(input())


def main():
    n, k = map(int, input().split())
    ans = list(map(int, input().split()))
    bns = list(map(int, input().split()))
    ans.sort()
    bns.sort()
    for x in range(n):
        if ans[x] == bns[x]:
            continue


for _ in range(t):
    main()
