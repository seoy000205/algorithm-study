T = int(input())
for test_case in range(1, T + 1):
    N = int(input())

    arr = [[0] * N for _ in range(N)]

    dx = [0, 1, 0, -1]
    dy = [1, 0, -1, 0]

    x, y = 0, 0
    d = 0

    for num in range(1, N*N+1):
        arr[x][y] = num

        nx = x + dx[d]
        ny = y + dy[d]

        # 벗어나거나 이미 있는 경우
        if not (0 <= nx < N and 0 <= ny < N) or arr[nx][ny] != 0:
            d = (d+1) % 4

            nx = x + dx[d]
            ny = y + dy[d]

        x, y = nx, ny

    print(f'#{test_case}')
    for i in range(N):
        print(*arr[i])