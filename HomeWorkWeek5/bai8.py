def np(n):
    s = ''
    while (n != 0):
        if (n%2==0):
            s+= '1'
        else:
            s+= '0'
        n //= 2
    return s
x,y = map(int,input().split())
a = np(x)
b = np(y)
cnt = 0
if (len(a)<len(b)):
    a = a+'0'*(len(b) - len(a))
else:
    b = b+'0'*(len(a)-len(b))
for i in range(len(a)):
    if (a[i] != b[i]):
        cnt += 1
print(cnt)