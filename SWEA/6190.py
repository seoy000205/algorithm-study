T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    num_list = list(map(int, input().split()))

    result = -1

    for i in range(N):
        for j in range(i+1, N):
            num = num_list[i] * num_list[j]

            cg_num = str(num)
            check = True

            # 단조 증가 여부 확인
            for k in range(len(cg_num)-1):
                if cg_num[k] > cg_num[k+1]:
                    check = False
                    break

            # 최댓값 갱신
            if check and num > result:
                result = num

    print(f'#{test_case} {result}')