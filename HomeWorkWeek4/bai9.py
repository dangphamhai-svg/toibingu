def isDif(n):
    a = [] 
    cnt = 0
    while (n!=0):
        cnt += 1
        r = n%10
        if (r not in a):
            a.append(r)
        n = n//10
    return cnt == len(a)
n = int(input())
for i in range(int(n**0.5)+1):
    if (isDif(i*i)):
        print(i*i,end=' ')