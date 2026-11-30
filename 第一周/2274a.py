t = int(input())


def main():
    n = int(input())
    nums = list(map(int, input().split()))
    number = 0
    for x in range(n - 1, -1, -1):
        if nums[x] < number:
            number = nums[x] - (number - nums[x])
        elif nums[x] > number:
            number = nums[x] + (nums[x] - number)
        else:
            number = number
    print(number // 2)


for _ in range(t):
    main()
