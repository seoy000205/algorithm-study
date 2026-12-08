T = int(input())
for test_case in range(1, T + 1):
    sudoku = [list(map(int, input().split())) for _ in range(9)]

    result = 1

    # 가로 세로 검사
    for i in range(9):
        row = [False] * 9
        col = [False] * 9

        for j in range(9):
            row[sudoku[i][j]-1] = True
            col[sudoku[j][i]-1] = True

        if not all(row) or not all(col):
            result = 0
            break

    # 3x3 구역 검사
    for i in (0, 3, 6):
        for j in (0, 3, 6):
            sum_is = [False] * 9
            for x in range(3):
                for y in range(3):
                    sum_is[sudoku[i+x][j+y]-1] = True

            if not all(sum_is):
                result = 0
                break

    print(f'#{test_case} {result}')