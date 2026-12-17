import math
def isTriangle(a, b, c):
    if (a+b>c) and (a+c>b) and (b+c>a):
        return True
    else:
        return False
    
a, b, c = map(int,input().split())
if (isTriangle(a,b,c) == False):
    print("Khong phai la ba canh cua tam giac")
else:
    p = (a+b+c)/2
    S = math.sqrt(p*(p-a)*(p-b)*(p-c))
    print(S)