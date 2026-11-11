a,b,m = map(int,input().split())
c,d,n = map(int,input().split())
D = a*d - b*c
Dx = m*d - b*n
Dy = a*n - m*c

if D != 0:
    x = Dx / D
    y = Dy / D
    print(x, y)

elif Dx == 0 and Dy == 0:
    print("Vo so nghiem")

else:
    print("Vo nghiem")