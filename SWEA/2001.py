T = int(input())
for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    fly = [list(map(int, input().split())) for _ in range(N)]

    max_sum = 0

    # 시작 위치 탐색
    for i in range(N-M+1):
        for j in range(N-M+1):

            fly_sum = 0

            # 파리채 영역 탐색
            for x in range(M):
                for y in range(M):
                    fly_sum += fly[i+x][j+y]

            # 최댓값 갱신
            if fly_sum > max_sum:
                max_sum = fly_sum

    print(f'#{test_case} {max_sum}')