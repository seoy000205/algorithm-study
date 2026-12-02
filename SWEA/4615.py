# import sys
# sys.stdin = open("input.txt", "r")

T = int(input())
for test_case in range(1, T + 1):
    N, M = map(int, input().split())

    # N x N 크기의 판 생성
    rock_locate = []

    for i in range(N):
        rock_locate.append([0] * N)

    # 가운데 돌 4개 배치
    rock_locate[N // 2 - 1][N // 2 - 1] = 2
    rock_locate[N // 2 - 1][N // 2] = 1
    rock_locate[N // 2][N // 2 - 1] = 1
    rock_locate[N // 2][N // 2] = 2

    # 8방향 탐색
    dx = [-1, 1, 0, 0, -1, -1, 1, 1]
    dy = [0, 0, -1, 1, -1, 1, -1, 1]

    for _ in range(M):
        x, y, color = map(int, input().split())

        # 좌표 0부터 시작
        x -= 1
        y -= 1

        rock_locate[y][x] = color

        for j in range(8):
            nx = x + dx[j]
            ny = y + dy[j]

            # 뒤집을 상대방 돌의 위치 저장
            change = []

            # 보드 안에 있고 상대방 돌인 동안 계속 이동
            while 0 <= nx < N and 0 <= ny < N:
                if rock_locate[ny][nx] == 3 - color:
                    change.append((ny, nx))

                    nx += dx[j]
                    ny += dy[j]

                else:
                    break

            # 마지막에 내 돌을 만났다면 사이에 있는 돌 뒤집기
            if 0 <= nx < N and 0 <= ny < N:
                if rock_locate[ny][nx] == color:
                    for cy, cx in change:
                        rock_locate[cy][cx] = color

    # 흑돌, 백돌 개수 세기
    black = 0
    white = 0

    for row in rock_locate:
        black += row.count(1)
        white += row.count(2)

    print(f'#{test_case} {black} {white}')
