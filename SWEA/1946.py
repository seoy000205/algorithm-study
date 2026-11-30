import sys
sys.stdin = open("input.txt", "r")

T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    alpa_list = []

    for _ in range(N):
        alpa, num = input().split()
        num = int(num)

        for i in range(num):
            alpa_list.append(alpa)  # 모든 알파벳을 해당 갯수만큼 모두 하나의 리스트에 넣는다

    # 테스트 케이스 번호 출력
    print(f'#{test_case}')

    # 10글자씩 잘라서 출력
    for i in range(0, len(alpa_list), 10):
        print(''.join(alpa_list[i:i+10]))