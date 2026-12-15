T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    arr_90 = []
    for i in range(N):
        row = []

        for j in range(N-1, -1, -1):
            row.append(arr[j][i])

        arr_90.append(row)


    arr_180 = []
    for i in range(N-1, -1, -1):
        row = []

        for j in range(N-1, -1, -1):
            row.append(arr[i][j])

        arr_180.append(row)


    arr_270 = []
    for i in range(N-1, -1, -1):
        row = []

        for j in range(N):
            row.append(arr[j][i])

        arr_270.append(row)


    print(f'#{test_case}')

    for i in range(N):
        print(*arr_90[i], sep='', end=' ')
        print(*arr_180[i], sep='', end=' ')
        print(*arr_270[i], sep='')