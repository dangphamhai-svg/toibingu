def Fac(n):
    tich = 1
    for i in range(1,n+1):
        tich *=i
    return tich
n = int(input())
print(Fac(n))