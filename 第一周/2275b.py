k = int(input())


def main():
    n = int(input())
    # 1 发送到内存
    # 2 从内存中取出一个
    # 3 直接打印一个
    steps = list(map(int, input()))
    dnums = [1 for _ in range(n + 1)]
    dnums[0] = 0
    deq = []
    for index, child in enumerate(steps, start=1):
        if child == 1:
            dnums[index] = 0
            deq.append(index)
        elif child == 2:
            if deq:
                deq.pop()
            else:
                dnums[index] = 0
        elif child == 3:
            dnums[index] = 0
    print(sum(dnums) + len(deq))
    if sum(dnums) + len(deq) == 0:
        print()
        return
    for child in deq:
        dnums[child] = 1
    # print(dnums)
    print(" ".join(str(index) for index, child in enumerate(dnums) if child))


for _ in range(k):
    main()
