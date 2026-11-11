import math
a,b,c = map(int,input().split())
if (a==0):
    if (b == 0 and c!=0):
        print("Phuong trinh vo nghiem")
    elif (b==0) and c==0:
        print("Phuong trinh vo so nghiem")
    else:
        print("x = ",-c/b)
else:
    delta = math.sqrt(b*b - 4*a*c)
    x1 = (-b-delta)/(2*a)
    x2 = (-b+delta)/(2*a)
    print("x1 =",x1,"x2 =",x2)
    