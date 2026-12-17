def collatz(n):
    cnt = 1
    while (n!=1):
        if (n%2 == 0):
            n = n//2
        else:
            n = 3*n + 1
        cnt += 1
    return cnt
n = int(input())
ans = -1
id = -1
for i in range(1,n+1):
    if (collatz(i) > ans):
        ans = collatz(i)
        id = i
print(id,ans)