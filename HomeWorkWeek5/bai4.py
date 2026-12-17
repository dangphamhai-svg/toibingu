def Perfect_Num(n):
    total = 0
    for i in range(1,n):
        if (n%i == 0):
            total += i
    return total == n
n = int(input())
if (Perfect_Num(n)):
    print("YES")
    exit()
print("NO")