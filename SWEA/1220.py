T = 10
for test_case in range(1, T + 1):
    N = int(input())
    magnetic = [list(map(int, input().split())) for _ in range(N)]

    result = 0

    # 위에서 아래로 탐색
    for i in range(N):
        state = 0

        for j in range(N):
            # N극 발견
            if magnetic[j][i] == 1:
                state = 1

            # N극 이후 S극 만나면 붙음
            elif magnetic[j][i] == 2 and state == 1:
                result += 1
                state = 0

    print(f'#{test_case} {result}')