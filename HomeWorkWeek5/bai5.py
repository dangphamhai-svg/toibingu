a = list(map(int,input().split()))
k = int(input())
for i in range(len(a)):
    if (a[i] == k):
        print(i)
        exit()
print(-1)