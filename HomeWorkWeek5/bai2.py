def swp(a,b):
    tong = a+b
    b = a
    a = tong - a
    return (a,b)
a,b = map(int,input().split())
print(swp(a,b))