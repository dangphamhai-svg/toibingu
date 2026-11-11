import math
a,b,c = map(int,input().split())
if (a+b>c) and (a+c>b) and (b+c>a):
    if (a==b and b==c):
        print("Tam giac deu")
    elif (a==b and b!=c) or (b==c and c!=a) or(a == c and c!=b):
        print("Tam giac can")
    elif (a*a+b*b==c*c) or (a*a+c*c==b*b) or (b*b+c*c==a*a):
        print("Tam giac vuong")
    else:
        print("Tam giac thuong")
    p = (a+b+c)/2;
    S = math.sqrt(p*(p-a)*(p-b)*(p-c))
    print(S,a+b+c)
else:
    print("Khong la ba canh cua 1 tam giac")
