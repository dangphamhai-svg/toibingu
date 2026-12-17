def isP(n):
    rev = 0
    while (n!=0):
        rev = rev*10 + (n%10)
        n = n // 10
    return rev
cnt = 0
n = int(input())
while (isP(n) != n):
    n = n + isP(n)
    cnt += 1
print(cnt,n)
