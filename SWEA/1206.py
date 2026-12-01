# import sys
# sys.stdin = open("input.txt", "r")

T = 10
for test_case in range(1, T + 1):
    N = int(input())
    floor = list(map(int, input().split()))

    home = 0

    for i in range(2, N - 2):
        left = floor[i] - floor[i-1] 
        right = floor[i] - floor[i+1]
        left2 = floor[i] - floor[i-2] 
        right2 = floor[i] - floor[i+2]

        if min(left, left2, right, right2) > 0:
            home += min(left, left2, right, right2)

    print(f'#{test_case} {home}')