t = int(input())


def main():
    # 初始员工数，初始项目数，月份
    x, y, k = map(int, input().split())
    res = 0
    for _ in range(k):
        res += y % x
        x += 1
        y += 1
    print(res)


for _ in range(t):
    main()
