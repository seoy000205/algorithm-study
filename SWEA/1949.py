
# import sys
# sys.stdin = open("input.txt", "r")

T = int(input())

for test_case in range(1, T + 1):
    N, K = map(int, input().split())
    for _ in range(N):
        mountain = list(map(int, input().split()))

    # 상하좌우 이동
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    max_length = 0

    # 가장 높은 높이 찾기
    max_height = max(max(row) for row in mountain)

    def dfs(x, y, length, used):
        global max_length

        # 등산로 길이 최댓값 갱신
        if length > max_length:
            max_length = length

        # 상하좌우 탐색
        for d in range(4):
            nx = x + dx[d]
            ny = y + dy[d]

            # 지도 범위 확인
            if 0 <= nx < N and 0 <= ny < N:

                # 현재 위치보다 낮으면 이동 가능
                if mountain[nx][ny] < mountain[x][y]:
                    dfs(nx, ny, length + 1, used)

                # 공사를 사용하지 않았고, K만큼 깎아서 이동할 수 있다면
                elif not used and mountain[nx][ny] - K < mountain[x][y]:

                    # 기존 높이 저장
                    original = mountain[nx][ny]

                    # 현재 위치보다 1만 낮게 깎기
                    mountain[nx][ny] = mountain[x][y] - 1

                    # 공사 사용 상태로 DFS 진행
                    dfs(nx, ny, length + 1, True)

                    # 탐색이 끝나면 원래 높이로 복구
                    mountain[nx][ny] = original

    # 가장 높은 봉우리에서만 DFS 시작
    for i in range(N):
        for j in range(N):
            if mountain[i][j] == max_height:
                dfs(i, j, 1, False)

    print(f'#{test_case} {max_length}')
