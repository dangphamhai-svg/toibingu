def SumOfNum(n):
    Sum = 0
    while (n!=0):
        Sum += n%10
        n = n // 10
    return Sum
n = int(input())
n = abs(n)
print(SumOfNum(n))