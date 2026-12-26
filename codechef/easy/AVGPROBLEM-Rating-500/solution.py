# cook your dish here
t=int(input())
for i in range(t):
    a,b,c = map(int,input().split())
    for j in range(t):
        if (a+b)/2 > c:
            print('YES')
            break
        else:
            print('NO')
            break