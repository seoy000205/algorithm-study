T = int(input())
for test_case in range(1, T + 1):
    N, M, K = map(int, input().split())
    customer = list(map(int, input().split()))

    # 손님 도착순으로 정렬
    customer.sort()

    result = 'Possible'

    for i in range(N):
        # 손님이 도착한 시간까지 만들어진 붕어빵 개수
        bread = (customer[i] // M) * K

        # 만들어진 붕어빵보다 손님 수가 많으면
        if bread < i + 1:
            result = 'Impossible'
            break

    print(f'#{test_case} {result}')