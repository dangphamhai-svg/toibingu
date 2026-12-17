n = int(input())
cnt = 0
if (n%2==0):
    cnt +=1
for i in range(2,int(n**0.5)+1):
    if (n%i == 0):
        u1 = i
        u2 = n/i
        if (u1%2 == 0):
            cnt += 1
        if (u2%2==0 and u2!=u1):
            cnt += 1
print(cnt)