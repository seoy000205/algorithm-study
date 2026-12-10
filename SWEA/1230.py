T = 10
for test_case in range(1, T + 1):
    N = int(input())
    password = list(map(int, input().split()))
    M = int(input())
    command = input().split()

    i = 0

    for _ in range(M):
        edit = []

        if command[i] == 'I':
            x = int(command[i+1])
            y = int(command[i+2])

            for j in range(x):
                edit.append(password[j])

            for k in range(y):
                edit.append(int(command[i+3+k]))

            for l in range(x, len(password)):
                edit.append(password[l])

            i += 3 + y

        elif command[i] == 'D':
            x = int(command[i+1])
            y = int(command[i+2])

            for j in range(x):
                edit.append(password[j])

            for k in range(x+y, len(password)):
                edit.append(password[k])

            i += 3

        elif command[i] == 'A':
            y = int(command[i+1])

            edit = password

            for j in range(y):
                edit.append(int(command[i+2+j]))

            i += 2 + y

        password = edit

    print(f'#{test_case}', *password[:10])