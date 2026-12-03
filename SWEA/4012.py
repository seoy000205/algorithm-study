
T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    S = [list(map(int, input().split())) for _ in range(N)]

    visited = [False] * N
    min_taste = float('inf')

    def dfs(start, count):
        global min_taste

        # A음식에 들어갈 재료 N // 2개 선택한 경우
        if count == N // 2:
            A = []
            B = []

            # 선택한 재료는 A, 나머지는 B
            for i in range(N):
                if visited[i]:
                    A.append(i)
                else:
                    B.append(i)

            sum_A = 0
            sum_B = 0

            # 각 음식 시너지 계산
            for i in range(N // 2):
                for j in range(N // 2):
                    if i != j:
                        sum_A += S[A[i]][A[j]]
                        sum_B += S[B[i]][B[j]]

            # 두 음식의 맛 차이
            diff = abs(sum_A - sum_B)

            # 최솟값 갱신
            if diff < min_taste:
                min_taste = diff

            return

        # A음식에 들어갈 재료 조합 만들기
        for i in range(start, N):
            visited[i] = True
            dfs(i + 1, count + 1)
            visited[i] = False

    # 0번 재료부터 시작
    dfs(0, 0)

    print(f'#{test_case} {min_taste}')
