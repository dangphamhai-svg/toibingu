n = int(input())
a = list(map(int,input().split()))
for i in range(n):
    if (a[i] == 42):
        print("I've found the meaning of life!")
        exit()
print("It's a joke!")