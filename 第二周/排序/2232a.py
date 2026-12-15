t = int(input())


def main():
    n = int(input())
    ans = sorted(map(int, input().split()))
    if sum(ans) == n * ans[0]:
        return "0"
    mid = 0
    if n & 1:
        mid_index = n // 2
        midl, midr = mid_index, mid_index
        while midr < n:
            if ans[midl] == ans[midr]:
                mid += 1
                midl -= 1
                midr += 1
            else:
                mid = 2 * mid - 1
                break
    else:
        midl = n // 2 - 1
        midr = n // 2
        while midr < n:
            if ans[midl] == ans[midr]:
                mid += 1
                midl -= 1
                midr += 1
            else:
                mid = 2 * mid
                break
    return str((n - mid) // 2)


res = []
for _ in range(t):
    res.append(main())
print("\n".join(res))
