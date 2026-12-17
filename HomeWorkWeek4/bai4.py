n = int(input())
n = abs(n)
tong = 0
while (n!=0):
    tong += 1
    n = n // 10
print(tong)