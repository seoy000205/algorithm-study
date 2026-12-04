from collections import deque

T = int(input())

for test_case in range(1, T + 1):
    N, M, R, C, L = map(int, input().split())
    tunnel = [list(map(int, input().split())) for _ in range(N)]

    # 상하좌우
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    # 이동 가능한 방향
    locate = [
        [],
        [0, 1, 2, 3],  # 1번: 상하좌우
        [0, 1],        # 2번: 상하
        [2, 3],        # 3번: 좌우
        [0, 3],        # 4번: 상우
        [1, 3],        # 5번: 하우
        [1, 2],        # 6번: 하좌
        [0, 2]         # 7번: 상좌
    ]

    visited = [[False] * M for _ in range(N)]

    def bfs():
        q = deque()
        q.append((R, C, 1))
        visited[R][C] = True

        count = 1

        while q:
            x, y, time = q.popleft()

            # 제한 시간 넘으면 멈춤
            if time >= L:
                continue

            # 지금 위치에서 이동 가능 방향 탐색
            for d in locate[tunnel[x][y]]:
                nx = x + dx[d]
                ny = y + dy[d]

                # 지도 범위 확인
                if 0 <= nx < N and 0 <= ny < M:

                    # 방문했거나 터널이 없는 경우
                    if visited[nx][ny] or tunnel[nx][ny] == 0:
                        continue

                    # 다음 터널이 연결되는지 확인
                    next_turnel = [1, 0, 3, 2]

                    if next_turnel[d] not in locate[tunnel[nx][ny]]:
                        continue

                    visited[nx][ny] = True
                    q.append((nx, ny, time + 1))
                    count += 1

        return count

    result = bfs()

    print(f'#{test_case} {result}')
