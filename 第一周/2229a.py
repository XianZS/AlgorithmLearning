t = int(input())


def main():
    n = int(input())
    nums = sorted(map(int, input().split()))
    mid = (max(nums) + min(nums)) // 2
    print(max(max(nums) - mid, mid - min(nums)))


for _ in range(t):
    main()
