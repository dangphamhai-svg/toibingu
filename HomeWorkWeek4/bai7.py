def snt(n):
    if (n<2):
        return False
    for i in range(2,int(n**0.5)+1):
        if (n%i==0):
            return False
    return True
n = int(input())
ans = -1
for i in range(2,n+1):
    if (n%i == 0 and snt(i)):
        ans = i
print(ans)
