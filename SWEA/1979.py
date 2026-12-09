T = int(input())
for test_case in range(1, T + 1):
    N, K = map(int, input().split())

    puzzle = [list(map(int, input().split())) for _ in range(N)]

    sum_num = 0

    for i in range(N):
        row = 0
        col = 0
        for j in range(N):

            # 가로
            if puzzle[i][j] == 1:
                row += 1
            else:
                if row == K:
                    sum_num += 1
                row = 0

            # 세로
            if puzzle[j][i] == 1:
                col += 1
            else:
                if col == K:
                    sum_num += 1
                col = 0

        # 끝에서 한 번 더 검사
        if row == K:
            sum_num += 1
        if col == K:
            sum_num += 1

    print(f'#{test_case} {sum_num}')